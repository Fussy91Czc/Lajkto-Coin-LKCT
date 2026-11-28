"""Attach verified assets to an unpublished CATH GitHub draft."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import quote

TAG = "cath-v1.0.0-rc1"
REPOSITORY = "Fussy91Czc/Lajkto-Coin-LKCT"
BRANCH = "cath-1.0.0-rc1"
API = f"repos/{REPOSITORY}"
TITLE = "Catholic Coin (CATH) 1.0.0-rc1 · uzel, pool a peněženky"
NOTES = """CATH public release candidate. The operator ZIP contains the mining pool, node and pool guides, the whitepaper and Biblia Catholica in Czech, English and German. Android ARM64 1.0.0, Linux RC2 and Windows x64 RC1 are included below.

Na hlavní síti používej porty 43433 (SHA-256d), 43434 (Scrypt) a 43435 (RandomX). Veřejný testnet používá 43333–43335. Na fyzickém Androidu testnet přijal 402 podílů. První potvrzená mainnetová výplata dosud čeká. Windows ZIP nemá podpis Authenticode.

[Součásti a návody](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/tree/cath-1.0.0-rc1) · [Oficiální síť CATH](https://lajkto.eu/cath/mainnet/)
"""


def api(path, payload=None):
    args = ["gh", "api", "--hostname", "github.com"]
    body = None
    if payload is not None:
        args += ["--method", "POST", "--input", "-"]
        body = json.dumps(payload).encode()
    return json.loads(subprocess.check_output([*args, path], input=body))


def digest(path):
    with path.open("rb") as f:
        return "sha256:" + hashlib.file_digest(f, "sha256").hexdigest()


def candidate():
    page = 1
    while batch := api(f"{API}/releases?per_page=100&page={page}"):
        for release in batch:
            if release["tag_name"] == TAG:
                return release
        if len(batch) < 100:
            break
        page += 1
    return None


def main(directory, commit):
    if os.environ.get("GITHUB_REPOSITORY") != REPOSITORY or os.environ.get("GITHUB_REF_NAME") != BRANCH:
        raise ValueError("Expected the dedicated CATH candidate branch")
    if api(f"{API}/git/ref/heads/{BRANCH}")["object"]["sha"] != commit:
        raise ValueError("Candidate branch changed during verification")
    paths = {p.name: p for p in directory.iterdir() if p.is_file()}
    expected = {name: (p.stat().st_size, digest(p)) for name, p in paths.items()}
    release = candidate()
    if release is None:
        release = api(f"{API}/releases", {"tag_name": TAG, "target_commitish": commit, "name": TITLE,
                      "body": NOTES, "draft": True, "prerelease": True, "make_latest": "false"})
    if not release["draft"] or release["target_commitish"] != commit or not release["prerelease"]:
        raise ValueError("The existing release has a different target or channel")
    release_path = f"{API}/releases/{release['id']}"

    def observed():
        return {a["name"]: (a["size"], a.get("digest")) for a in api(f"{release_path}/assets?per_page=100")}

    already = observed()
    if any(expected.get(name) != value for name, value in already.items()):
        raise ValueError("An existing release asset differs")
    for name in sorted(expected.keys() - already.keys()):
        if not release["draft"]:
            raise ValueError("Published release is incomplete")
        endpoint = f"https://uploads.github.com/{release_path}/assets?name={quote(name, safe='')}"
        subprocess.run(["gh", "api", "--method", "POST", endpoint, "-H", "Content-Type: application/octet-stream",
                        "--input", str(paths[name]), "--silent"], check=True)
    if observed() != expected:
        raise ValueError("GitHub sizes and SHA-256 digests differ from the local manifest")
    if not api(release_path)["draft"]:
        raise ValueError("Expected an unpublished draft")
    print(f"Draft release {release['id']} | {len(expected)} verified assets | {commit}")



if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
