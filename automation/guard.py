"""Inspect selected managed-resource changes; not a full policy engine."""
import json
import sys

RULES = {"azurerm_storage_account": {
    "public_network_access_enabled": False,
    "shared_access_key_enabled": False,
    "https_traffic_only_enabled": True,
    "min_tls_version": "TLS1_2",
    "allow_nested_items_to_be_public": False},
    "azurerm_subnet": {"default_outbound_access_enabled": False}}

def inspect(plan):
    if not isinstance(plan.get("resource_changes"), list):
        return ["Missing resource changes"]
    errors = []
    for item in plan["resource_changes"]:
        if item.get("mode", "managed") != "managed":
            continue
        change = item["change"]
        if "delete" in change["actions"]:
            errors.append(item["address"] + ": destructive change")
        if change["actions"] == ["delete"]:
            continue
        after = change.get("after") or {}
        unknown = change.get("after_unknown") or {}
        for key, expected in RULES.get(item["type"], {}).items():
            if unknown.get(key) or after.get(key) != expected:
                errors.append(item["address"] + ": unverified " + key)
    return errors

if __name__ == "__main__":
    with open(sys.argv[1]) as stream:
        errors = inspect(json.load(stream))
    print("\n".join(errors) if errors else "Selected plan checks passed")
    sys.exit(bool(errors))
