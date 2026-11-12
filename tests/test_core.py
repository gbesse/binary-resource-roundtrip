import unittest,copy,json
from binary_resource_roundtrip import run
DEMO={'base64': 'iVBORw0KGgr/AA==', 'mime': 'image/png'}
class DomainTests(unittest.TestCase):
 def test_binary_never_lossy_text(self):
  x=run(DEMO);self.assertEqual(x['content']['type'],'blob');self.assertTrue(x['roundtrip_exact']);self.assertFalse(x['lossy_text_roundtrip_exact'])
 def test_utf8_text(self):
  x=run({'base64':'w6k=','mime':'text/plain'});self.assertEqual(x['content']['text'],'é');self.assertTrue(x['roundtrip_exact'])
 def test_declared_text_must_be_valid(self):
  with self.assertRaises(ValueError):run(dict(DEMO,mime='text/plain'))
