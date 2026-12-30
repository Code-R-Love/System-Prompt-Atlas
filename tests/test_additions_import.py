from contextlib import redirect_stdout
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch
from tests import test_atlas as fixture

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('atlas_additions_import',ROOT/'scripts/import_additions.py');importer=importlib.util.module_from_spec(spec);spec.loader.exec_module(importer)

class AdditionsImportTests(unittest.TestCase):
    def setUp(self):
        fixture.AtlasTests.setUp(self)
        self.payloads={'LICENSE.md':b'GNU GENERAL PUBLIC LICENSE\nSynthetic fixture.\n','system.txt':b'Synthetic system instruction.\n'}
        files=[]
        for path,data in self.payloads.items():
            files.append({'sourcePath':path,'blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),'mode':'100644','bytes':len(data),'provider':'SourceLicenses' if path=='LICENSE.md' else 'ExampleAgent','kind':'license' if path=='LICENSE.md' else 'prompt-document'})
        self.plan={'schemaVersion':1,'collections':[{'id':'example','repository':'example/prompts','commit':'c'*40,'defaultBranch':'main','sourceType':'community-capture','license':'GPL-3.0','licenses':['LICENSE.md'],'selectionNotes':'Synthetic test selection','files':files}]}
        (self.root/'sources/additions-plan.json').write_text(json.dumps(self.plan));self.before=(self.root/'sources/manifest.json').read_bytes()
    def fetch(self,url):
        if '/git/commits/' in url:return json.dumps({'sha':'c'*40,'committer':{'date':'2026-12-30T00:00:00Z'}}).encode()
        return self.payloads[url.rsplit('/',1)[-1]]
    def invoke(self):
        with patch.object(importer,'ROOT',self.root),patch.object(importer,'fetch',side_effect=self.fetch),redirect_stdout(io.StringIO()):importer.main()
    def test_import_preserves_bytes_and_previous_metadata(self):
        self.invoke();self.assertEqual((self.root/'collections/example/system.txt').read_bytes(),self.payloads['system.txt'])
        backups=list((self.root/'.local/backups').glob('*/sources/manifest.json'));self.assertEqual(len(backups),1);self.assertEqual(backups[0].read_bytes(),self.before)
        index=json.loads((self.root/'catalog/index.json').read_text());self.assertEqual(index['stats']['artifacts'],7);self.assertEqual(index['stats']['addedPromptArtifacts'],1)
    def test_corrupt_download_does_not_change_current_collection(self):
        self.payloads['system.txt']=b'corrupted'
        with self.assertRaisesRegex(ValueError,'identity mismatch'):self.invoke()
        self.assertEqual((self.root/'sources/manifest.json').read_bytes(),self.before);self.assertFalse((self.root/'collections/example').exists())
    def test_catalog_failure_rolls_back_installed_files_and_metadata(self):
        with patch.object(importer,'build_index',side_effect=ValueError('synthetic catalog failure')):
            with self.assertRaisesRegex(ValueError,'synthetic catalog failure'):self.invoke()
        self.assertEqual((self.root/'sources/manifest.json').read_bytes(),self.before);self.assertFalse((self.root/'collections/example').exists());self.assertFalse((self.root/'sources/collections.json').exists())

if __name__=='__main__':unittest.main()
