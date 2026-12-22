"""Validate and render a deterministic environment contract."""
import argparse
import ipaddress
import json
import re
from pathlib import Path

FIELDS = {"environment", "prefix", "location", "network", "subnet", "storage_name", "owner", "retention_days"}

def render(config):
    if set(config) != FIELDS:
        raise ValueError("Unexpected or missing configuration fields")
    if config["environment"] not in {"dev", "prod"}:
        raise ValueError("Unsupported environment")
    if not re.fullmatch(r"[a-z][a-z0-9-]{2,30}", config["prefix"]):
        raise ValueError("Invalid prefix")
    if not config["prefix"].endswith("-" + config["environment"]):
        raise ValueError("Prefix must identify environment")
    if config["location"] not in {"uksouth", "ukwest"}:
        raise ValueError("Location outside approved regions")
    network = ipaddress.IPv4Network(config["network"])
    subnet = ipaddress.IPv4Network(config["subnet"])
    if not subnet.subnet_of(network) or subnet == network or subnet.prefixlen > 28:
        raise ValueError("Invalid workload subnet")
    if not re.fullmatch(r"[a-z0-9]{3,24}", config["storage_name"]):
        raise ValueError("Invalid storage name")
    if not isinstance(config["owner"], str) or not config["owner"].strip():
        raise ValueError("Owner required")
    days = config["retention_days"]
    if type(days) is not int or not (7 <= days <= 365):
        raise ValueError("Invalid retention")
    if config["environment"] == "prod" and days < 30:
        raise ValueError("Production retention must be at least 30 days")
    return dict(config)

def validate_pair(first, second):
    a, b = render(first), render(second)
    if a["environment"] == b["environment"] or a["storage_name"] == b["storage_name"]:
        raise ValueError("Environment identifiers must be distinct")
    if ipaddress.ip_network(a["network"]).overlaps(ipaddress.ip_network(b["network"])):
        raise ValueError("Environment networks overlap")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = render(json.loads(args.config.read_text()))
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")

if __name__ == "__main__":
    main()
