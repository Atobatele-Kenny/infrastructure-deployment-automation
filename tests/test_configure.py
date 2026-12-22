import json
import unittest
from pathlib import Path
from automation.configure import render, validate_pair

class ConfigTests(unittest.TestCase):
    def setUp(self):
        self.dev = json.loads(Path("environments/dev.json").read_text())
        self.prod = json.loads(Path("environments/prod.json").read_text())
    def test_examples(self):
        validate_pair(self.dev, self.prod)
    def test_deterministic(self):
        self.assertEqual(render(self.dev), self.dev)
    def test_overlap(self):
        with self.assertRaises(ValueError):
            validate_pair(self.dev, dict(self.prod, network=self.dev["network"], subnet=self.dev["subnet"]))
    def test_outside_subnet(self):
        with self.assertRaises(ValueError):
            render(dict(self.dev, subnet="10.99.1.0/24"))
    def test_prod_retention(self):
        with self.assertRaises(ValueError):
            render(dict(self.prod, retention_days=7))
    def test_unknown_field(self):
        with self.assertRaises(ValueError):
            render(dict(self.dev, password="example"))
    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            render(dict(self.dev, storage_name="Invalid-Name"))
