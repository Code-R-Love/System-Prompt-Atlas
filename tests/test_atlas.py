from contextlib import redirect_stdout,redirect_stderr
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from atlaslib import build_index,catalog_files,classify,filename_date,resolve,safe_archive_path,search,select,write_catalog
from atlas import main

class AtlasTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='atlas-test-');self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
        (self.root/'archive').mkdir();(self.root/'sources').mkdir()
        self.files={'OpenAI/first.md':b'Return JSON. Keep unknown values null.\n','OpenAI/second-2026-12-01.md':b'Return JSON. Keep unknown values null.\n','Anthropic/skills/example/SKILL.md':b'An example skill.\n','Meta/image.woff2':b'\x00\xff\xfe','Meta/shortcut':b'../target.md'}
        records=[]
        for path,data in self.files.items():
            target=safe_archive_path(self.root,path);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
            records.append({'path':path,'blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),'mode':'120000' if path=='Meta/shortcut' else '100644'})
        (self.root/'sources/upstream.json').write_text(json.dumps({'repository':'asgeirtj/system_prompts_leaks','commit':'a'*40}),encoding='utf-8')
        (self.root/'sources/manifest.json').write_text(json.dumps(records),encoding='utf-8');self.index=write_catalog(self.root)
    def run_cli(self,*args):
        out=io.StringIO();err=io.StringIO()
        with redirect_stdout(out),redirect_stderr(err):code=main(args,root=self.root)
        return code,out.getvalue(),err.getvalue()
    def test_counts_and_duplicates_reflect_files_not_prompt_claims(self):
        self.assertEqual(self.index['stats']['artifacts'],5);self.assertEqual(self.index['stats']['providers'],3);self.assertEqual(self.index['stats']['uniqueBlobs'],4);self.assertEqual(len(self.index['duplicates']),1)
    def test_content_search_is_literal_case_insensitive_and_all_terms(self):
        self.assertEqual(len(search(self.index,'JSON UNKNOWN',content=True,root=self.root)),2)
        self.assertEqual(len(search(self.index,'JSON UNKNOWN',root=self.root)),0)
        self.assertEqual(search(self.index,'[.*]',content=True,root=self.root),[])
    def test_unique_search_filters_before_deduplicating(self):
        self.assertEqual(len(search(self.index,'second',unique=True,root=self.root)),1)
        self.assertEqual(len(search(self.index,'json',content=True,unique=True,root=self.root)),1)
    def test_provider_kind_and_unknown_filters(self):
        self.assertEqual(len(select(self.index,provider='openai')),2)
        self.assertEqual(len(select(self.index,kind='skill')),1)
        with self.assertRaises(ValueError):select(self.index,provider='unknown')
        with self.assertRaises(ValueError):search(self.index,'   ',root=self.root)
    def test_exact_resolution_supports_windows_paths_and_ids(self):
        e=resolve(self.index,'archive/OpenAI/first.md');self.assertEqual(resolve(self.index,e['id']),e);self.assertEqual(resolve(self.index,'OpenAI\\first.md'),e)
        with self.assertRaises(ValueError):resolve(self.index,'first')
    def test_blob_verification_detects_modified_and_missing_or_extra_files(self):
        path=safe_archive_path(self.root,'OpenAI/first.md');path.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError,'mismatch'):build_index(self.root)
        path.write_bytes(self.files['OpenAI/first.md']);(self.root/'archive/extra.txt').write_text('unexpected')
        with self.assertRaisesRegex(ValueError,'coverage'):build_index(self.root)
    def test_path_traversal_and_windows_special_characters_are_rejected(self):
        for path in ('../outside','/outside','C:/outside','a\\b','a/../b','bad:name'):
            with self.subTest(path=path),self.assertRaises(ValueError):safe_archive_path(self.root,path)
    def test_classification_preserves_symlink_metadata_without_following(self):
        e=resolve(self.index,'Meta/shortcut');self.assertEqual(e['kind'],'link-target');self.assertEqual(e['upstreamMode'],'120000');self.assertFalse(safe_archive_path(self.root,e['path']).is_symlink())
        self.assertEqual(classify('OpenAI/tool-search.md','100644',True),'tool-document')
    def test_filename_dates_are_explicit_and_valid(self):
        self.assertEqual(filename_date('a/thing-2026-12-01.md'),'2026-12-01');self.assertIsNone(filename_date('a/thing-2026-99-99.md'));self.assertIsNone(filename_date('a/current.md'))
    def test_generated_outputs_are_deterministic_and_link_to_local_archive(self):
        self.assertEqual(catalog_files(self.index),catalog_files(build_index(self.root)))
        self.assertIn('../archive/OpenAI/first.md',catalog_files(self.index)['OpenAI.md'])
        self.assertIn('sourceUrl',catalog_files(self.index)['index.csv'])
    def test_cli_list_and_search_return_machine_readable_totals(self):
        code,out,_=self.run_cli('list','--provider','OpenAI','--limit','1','--json');data=json.loads(out);self.assertEqual(code,0);self.assertEqual(data['total'],2);self.assertEqual(data['shown'],1)
        code,out,_=self.run_cli('search','JSON','--content','--unique','--json');self.assertEqual(code,0);self.assertEqual(json.loads(out)['total'],1)
    def test_cli_compare_and_binary_refusal(self):
        code,out,_=self.run_cli('compare','OpenAI/first.md','OpenAI/second-2026-12-01.md','--stat');self.assertEqual(code,0);self.assertTrue(json.loads(out)['identical'])
        code,_,error=self.run_cli('compare','Meta/image.woff2','OpenAI/first.md');self.assertEqual(code,2);self.assertIn('text artifacts',error)
    def test_cli_export_round_trip_and_overwrite_protection(self):
        target=self.root/'exports/example.jsonl'
        code,_,_=self.run_cli('export','--provider','OpenAI','--unique','--with-text','--output',str(target));self.assertEqual(code,0);data=[json.loads(line) for line in target.read_text(encoding='utf-8').splitlines()];self.assertEqual(len(data),1);self.assertIn('Return JSON',data[0]['content'])
        code,_,_=self.run_cli('export','--output',str(target));self.assertEqual(code,2)
        code,_,_=self.run_cli('export','--output',str(self.root/'atlaslib.py'),'--overwrite');self.assertEqual(code,2)
    def test_cli_verify_detects_stale_catalog(self):
        code,out,_=self.run_cli('verify','--json');self.assertEqual(code,0);self.assertTrue(json.loads(out)['verified'])
        (self.root/'catalog/OpenAI.md').write_text('stale',encoding='utf-8');code,_,error=self.run_cli('verify');self.assertEqual(code,2);self.assertIn('differs',error)
    def test_cli_show_source_does_not_dump_prompt_and_binary_show_is_rejected(self):
        code,out,_=self.run_cli('show','OpenAI/first.md','--source');self.assertEqual(code,0);self.assertEqual(json.loads(out)['path'],'OpenAI/first.md')
        code,_,_=self.run_cli('show','Meta/image.woff2');self.assertEqual(code,2)

if __name__=='__main__':unittest.main()
