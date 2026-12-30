import hashlib
import json
from pathlib import Path
import unittest
from tests import test_atlas as fixture
from atlaslib import build_index,catalog_files,make_entry,resolve,safe_archive_path,search,select,write_catalog

class CollectionTests(unittest.TestCase):
    run_cli=fixture.AtlasTests.run_cli
    def setUp(self):
        fixture.AtlasTests.setUp(self)
        self.before={e['path']:e['id'] for e in self.index['entries']}
        path='Sources/example/templates/system.md';data=b'Published source template: {{context}}.\n'
        target=safe_archive_path(self.root,path);target.parent.mkdir(parents=True);target.write_bytes(data)
        record={'path':path,'sourcePath':'templates/system.md','sourceId':'example','provider':'ExampleAgent','kind':'prompt-document','blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),'mode':'100644'}
        manifest=json.loads((self.root/'sources/manifest.json').read_text());manifest.append(record);(self.root/'sources/manifest.json').write_text(json.dumps(manifest))
        registry={'schemaVersion':1,'collections':[{'id':'example','repository':'example/agent','commit':'b'*40,'defaultBranch':'dev','sourceType':'project-published','license':'Apache-2.0','licensePaths':['archive/OpenAI/first.md']}]}
        (self.root/'sources/collections.json').write_text(json.dumps(registry));self.index=write_catalog(self.root)
    # Reuse the fixture setup, but not the baseline-only assertions from AtlasTests.
    def test_collection_uses_its_own_repository_and_source_path(self):
        e=select(self.index,collection='example')[0]
        self.assertEqual(e['archivePath'],'collections/example/templates/system.md')
        self.assertIn('example/agent/blob/'+'b'*40+'/templates/system.md',e['sourceUrl'])
        self.assertIn('/commits/dev/templates/system.md',e['historyUrl'])
        self.assertEqual(e['sourceType'],'project-published');self.assertEqual(e['sourceLicense'],'Apache-2.0')
        self.assertEqual(resolve(self.index,'collections\\example\\templates\\system.md'),e)
    def test_provenance_and_collection_filters_work_with_search_and_cli(self):
        self.assertEqual(len(select(self.index,provenance='project-published')),1)
        self.assertEqual(len(search(self.index,'context',content=True,collection='example',root=self.root)),1)
        code,out,_=self.run_cli('list','--collection','example','--json');self.assertEqual(code,0);self.assertEqual(json.loads(out)['total'],1)
        code,_,_=self.run_cli('list','--collection','absent');self.assertEqual(code,2)
    def test_original_ids_remain_stable_and_marginal_counts_are_real(self):
        for e in self.index['entries']:
            if e['path'] in self.before:self.assertEqual(e['id'],self.before[e['path']])
        self.assertEqual(self.index['stats']['sources'],2);self.assertEqual(self.index['stats']['newUniqueContents'],1)
    def test_extra_file_is_detected_outside_primary_archive(self):
        (self.root/'collections/example/unlisted.txt').write_text('unlisted')
        with self.assertRaisesRegex(ValueError,'coverage'):build_index(self.root)
    def test_generated_links_point_to_the_correct_collection(self):
        files=catalog_files(self.index);self.assertIn('../collections/example/templates/system.md',files['ExampleAgent.md']);self.assertIn('example/agent',files['SOURCES.md']);self.assertIn('1 new distinct contents',files['COVERAGE.md'])
