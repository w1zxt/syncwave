import unittest,tempfile
from pathlib import Path
from syncwave.sync import sync

class SyncTests(unittest.TestCase):
    def test_copy_and_conflict(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a';b=Path(d)/'b';a.mkdir();(a/'x').write_text('one')
            self.assertEqual(sync(a,b)[0]['action'],'copy')
            self.assertFalse(b.exists())
            sync(a,b,True)
            self.assertEqual((b/'x').read_text(),'one')
            (a/'x').write_text('two')
            self.assertEqual(sync(a,b,True)[0]['action'],'conflict')
            self.assertEqual((b/'x').read_text(),'one')
            sync(a,b,True,True)
            self.assertEqual((b/'x').read_text(),'two')
