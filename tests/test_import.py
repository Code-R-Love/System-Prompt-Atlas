from contextlib import redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('atlas_sync',ROOT/'scripts/sync.py');sync=importlib.util.module_from_spec(spec);spec.loader.exec_module(sync)

class ImportTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='atlas-import-test-');self.addCleanup(self.temp.cleanup);base=Path(self.temp.name);self.source=base/'source';self.source.mkdir();self.root=base/'atlas';self.root.mkdir()
        self.run_git('init','-b','main');self.run_git('config','user.name','Atlas Test');self.run_git('config','user.email','test@example.invalid');self.run_git('config','core.autocrlf','false')
        (self.source/'LICENSE').write_text('CC0 1.0 Universal\nSynthetic test fixture.\n',encoding='utf-8')
        (self.source/'OpenAI').mkdir();(self.source/'OpenAI/test.md').write_text('Synthetic prompt fixture.\n',encoding='utf-8')
        workflow=self.source/'.github/workflows/source.yml';workflow.parent.mkdir(parents=True);workflow.write_text('This is inert fixture data, not a workflow to execute.\n',encoding='utf-8')
        self.run_git('add','.')
        blob=subprocess.check_output(['git','-C',str(self.source),'hash-object','-w','--stdin'],input=b'OpenAI/test.md').decode().strip()
        self.run_git('update-index','--add','--cacheinfo',f'120000,{blob},shortcut')
        self.run_git('commit','-m','fixture');self.sha=self.run_git('rev-parse','HEAD').strip();self.cache=self.source/'.git'
        old=self.root/'archive/old.txt';old.parent.mkdir();old.write_text('Preserve me',encoding='utf-8')
    def run_git(self,*args):return subprocess.check_output(['git','-C',str(self.source),*args],stderr=subprocess.DEVNULL,text=True)
    def test_import_preserves_old_files_and_exact_source_blobs(self):
        with redirect_stdout(io.StringIO()):index=sync.import_snapshot(self.cache,self.sha,self.root)
        self.assertEqual(index['stats']['artifacts'],4)
        self.assertEqual((self.root/'archive/shortcut').read_bytes(),b'OpenAI/test.md');self.assertFalse((self.root/'archive/shortcut').is_symlink())
        self.assertFalse((self.root/'.github/workflows/source.yml').exists());self.assertTrue((self.root/'archive/.github/workflows/source.yml').exists())
        backups=list((self.root/'.local/backups').glob('*/archive/old.txt'));self.assertEqual(len(backups),1);self.assertEqual(backups[0].read_text(),'Preserve me')
        self.assertEqual(json.loads((self.root/'sources/upstream.json').read_text())['commit'],self.sha)
    def test_failed_staging_validation_leaves_existing_archive_untouched(self):
        with patch.object(sync,'write_catalog',side_effect=ValueError('synthetic validation failure')):
            with self.assertRaisesRegex(ValueError,'synthetic validation failure'):sync.import_snapshot(self.cache,self.sha,self.root)
        self.assertEqual((self.root/'archive/old.txt').read_text(),'Preserve me');self.assertFalse((self.root/'catalog').exists())
        self.assertFalse(list((self.root/'.local').glob('snapshot-*')))
    def test_primary_refresh_keeps_additional_collections_and_their_sources(self):
        from atlaslib import safe_archive_path,write_catalog
        import hashlib
        with redirect_stdout(io.StringIO()):sync.import_snapshot(self.cache,self.sha,self.root)
        data=b'Independent source template.\n';path='Sources/extra/system.md';target=safe_archive_path(self.root,path);target.parent.mkdir(parents=True);target.write_bytes(data)
        manifest=json.loads((self.root/'sources/manifest.json').read_text());manifest.append({'path':path,'sourcePath':'system.md','sourceId':'extra','provider':'ExtraAgent','kind':'prompt-document','mode':'100644','blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()})
        (self.root/'sources/manifest.json').write_text(json.dumps(manifest))
        registry={'schemaVersion':1,'collections':[{'id':'extra','repository':'example/extra','commit':'f'*40,'sourceType':'project-published','license':'Apache-2.0'}]}
        (self.root/'sources/collections.json').write_text(json.dumps(registry));write_catalog(self.root)
        with redirect_stdout(io.StringIO()):index=sync.import_snapshot(self.cache,self.sha,self.root)
        self.assertEqual(target.read_bytes(),data);self.assertEqual(index['stats']['artifacts'],5);self.assertEqual(index['stats']['sources'],2)
        self.assertEqual(json.loads((self.root/'sources/collections.json').read_text()),registry)

if __name__=='__main__':unittest.main()
