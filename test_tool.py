import unittest
from tool import validate
E=[{"id":"e","topic":"synthetic","status":"supported"}]
class TestDemo(unittest.TestCase):
 def test_supported(self):self.assertEqual(validate(E,[{"id":"c","topic":"synthetic","refs":["e"]}])["status"],"reference-check-passed")
 def test_missing(self):self.assertEqual(validate(E,[{"id":"c","topic":"synthetic","refs":["x"]}])["status"],"blocked")
 def test_mismatch(self):self.assertEqual(validate(E,[{"id":"c","topic":"other","refs":["e"]}])["status"],"blocked")
 def test_empty(self):self.assertEqual(validate(E,[])["status"],"blocked")
 def test_unsupported(self):self.assertEqual(validate([{"id":"e","topic":"synthetic","status":"contradicted"}],[{"id":"c","topic":"synthetic","refs":["e"]}])["status"],"blocked")
