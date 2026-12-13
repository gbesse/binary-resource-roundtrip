import unittest
from binary_resource_roundtrip import run

class DecemberRegression(unittest.TestCase):
    def test_json_with_parameters_preserves_text_representation(self):
        result = run({"base64":"eyJ4IjoxfQ==","mime":"Application/JSON; charset=utf-8"})
        self.assertEqual(result["content"]["type"],"text")
        self.assertEqual(result["content"]["text"],'{"x":1}')
        self.assertEqual(result["content"]["mimeType"],"Application/JSON; charset=utf-8")
