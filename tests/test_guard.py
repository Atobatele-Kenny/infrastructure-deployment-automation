import unittest
from automation.guard import inspect, RULES

def plan(after, unknown=None, actions=None):
    return {"resource_changes": [{"address": "storage", "type": "azurerm_storage_account",
        "change": {"after": after, "after_unknown": unknown or {}, "actions": actions or ["create"]}}]}

class GuardTests(unittest.TestCase):
    def test_secure(self):
        self.assertEqual(inspect(plan(RULES["azurerm_storage_account"])), [])
    def test_public(self):
        self.assertTrue(inspect(plan(dict(RULES["azurerm_storage_account"], public_network_access_enabled=True))))
    def test_unknown(self):
        self.assertTrue(inspect(plan(RULES["azurerm_storage_account"], {"min_tls_version": True})))
    def test_replacement(self):
        self.assertTrue(inspect(plan(RULES["azurerm_storage_account"], actions=["delete", "create"])))
    def test_missing(self):
        self.assertTrue(inspect({}))
