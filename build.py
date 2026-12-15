"""Build an unsigned data-only bundle with Python 3.11+."""
import json
import os
from pathlib import Path
import re
import tomllib

root = Path(__file__).resolve().parent
manifest = tomllib.loads((root / "manifest.toml").read_text(encoding="utf-8"))
version = manifest["version"]
if not re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", version):
    raise SystemExit("Expected a stable SemVer")
if os.getenv("GITHUB_REF_TYPE") == "tag" and os.getenv("GITHUB_REF_NAME") != f"v{version}":
    raise SystemExit("Release tag must match the provider version")
if (manifest["id"] != "adobe-commerce-credentials"
        or manifest["credential_provider"] is not True or manifest["kinds"] != []
        or set(manifest) != {"id", "version", "credential_provider", "kinds", "hosts",
                             "hosts_from_credentials", "credential_types"}):
    raise SystemExit("Expected the standalone Adobe Commerce credential provider")
paas, saas = manifest["credential_types"]
if (paas["id"] != "paas" or paas["auth"] != {"kind": "bearer", "token": "token"}
        or saas["id"] != "saas" or saas["auth"]["kind"] != "oauth2_client_credentials"
        or manifest["hosts"] != ["ims-na1.adobelogin.com"]
        or saas["auth"]["token_url"] != "https://ims-na1.adobelogin.com/ims/token/v3"):
    raise SystemExit("Review the changed authentication contract before releasing")
for contract, key in [(paas, "token"), (saas, "client_secret")]:
    secrets = [f["name"] for f in contract["fields"] if f.get("secret")]
    if secrets != [key] or any("default" in f for f in contract["fields"]):
        raise SystemExit("Unexpected secret fields or credential defaults")
out = root / "dist" / f"adobe-commerce-credentials-{version}.wormation-plugin"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({"manifest": manifest, "component": ""}, separators=(",", ":")), encoding="utf-8")
print(out)
