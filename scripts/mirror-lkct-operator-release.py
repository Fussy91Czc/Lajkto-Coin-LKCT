#!/usr/bin/env python3
"""Verify official signed LKCT node archives and mirror them with the public pool kit."""

import argparse
import hashlib
import json
import re
import runpy
import subprocess
import tempfile
import urllib.request
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "operator-releases/pq-100000.json"
POOL_ARCHIVE = "LKCT-Pool-v1.2-PQ-100000-Starter-Kit.zip"
POOL_ARCHIVE_DATE = "2026-12-10T00:00:00Z"
TRUSTED_KEY_DER_SHA256 = "d15136fe5b1165bb8742ff22fea0090f021acd0dbcd412e5092b70b4228690d6"
MIRROR = runpy.run_path(str(ROOT / "scripts/mirror-wallet-release.py"))


def fetch_asset(opener, output, asset):
    name = asset["name"]
    expected_size = asset["bytes"]
    expected_hash = asset["sha256"]
    if not (
        re.fullmatch(r"LKCT-Node-PQ-100000-Linux(?:-Ubuntu22\.04-Debian11)?-x86_64-signed\.zip", name)
        and type(expected_size) is int
        and 1 <= expected_size <= 100_000_000
        and re.fullmatch(r"[a-f0-9]{64}", expected_hash)
    ):
        raise ValueError(f"Unrecognized LKCT node archive metadata: {name}")
    url = MIRROR["allowed_url"](f"https://lajkto.eu/lkct/downloads/{name}", "LKCT")
    destination = output / name
    with tempfile.TemporaryDirectory(dir=output) as temp:
        candidate = Path(temp) / name
        request = urllib.request.Request(url, headers={"User-Agent": "LKCT-Operator-Release-Mirror/1"})
        with opener.open(request, timeout=90) as response, candidate.open("wb") as stream:
            received = 0
            while chunk := response.read(1024 * 1024):
                received += len(chunk)
                if received > expected_size:
                    raise ValueError(f"Unexpected size of {name}")
                stream.write(chunk)
        if received != expected_size or MIRROR["sha256"](candidate) != expected_hash:
            raise ValueError(f"Downloaded archive differs from reviewed bytes: {name}")
        verify_node_signature(candidate)
        candidate.replace(destination)
    return destination


def verify_node_signature(path):
    with zipfile.ZipFile(path) as archive, tempfile.TemporaryDirectory() as temp:
        names = archive.namelist()
        has_portable_runtime = "Ubuntu22.04-Debian11" in path.name
        key_name = "release-public.pem" if has_portable_runtime else "release-ed25519-public.pem"
        unsigned_members = {"SHA256SUMS", "SHA256SUMS.sig", key_name}
        payload_name = path.name.removesuffix("-signed.zip") + ".tar.gz"
        signed_members = {payload_name, "README.txt", "release-manifest.json"} if has_portable_runtime else {payload_name}
        if len(names) != len(set(names)) or set(names) != unsigned_members | signed_members:
            raise ValueError(f"Unexpected node archive members in {path.name}")
        folder = Path(temp)
        for name in unsigned_members:
            if archive.getinfo(name).file_size > 8192:
                raise ValueError(f"Unexpected verification metadata size: {name}")
            (folder / name).write_bytes(archive.read(name))
        public_key = folder / key_name
        key_der = subprocess.check_output(
            ["openssl", "pkey", "-pubin", "-in", str(public_key), "-outform", "DER"], timeout=10
        )
        if hashlib.sha256(key_der).hexdigest() != TRUSTED_KEY_DER_SHA256:
            raise ValueError(f"Unexpected LKCT release signing key in {path.name}")
        subprocess.run(
            ["openssl", "pkeyutl", "-verify", "-rawin", "-pubin", "-inkey", str(public_key),
             "-in", str(folder / "SHA256SUMS"), "-sigfile", str(folder / "SHA256SUMS.sig")],
            check=True, timeout=10,
        )
        verified = set()
        for line in (folder / "SHA256SUMS").read_text(encoding="ascii").splitlines():
            match = re.fullmatch(r"([a-f0-9]{64})  ([A-Za-z0-9._-]+)", line)
            if not match:
                raise ValueError(f"Invalid signed checksum listing in {path.name}")
            digest, name = match.groups()
            if name in verified or name not in signed_members:
                raise ValueError(f"Unexpected signed checksum entry: {name}")
            with archive.open(name) as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
                    raise ValueError(f"Signed payload checksum differs: {name}")
            verified.add(name)
        if verified != signed_members:
            raise ValueError(f"Signed checksum listing omits expected members of {path.name}")


def build_public_pool_kit(output):
    result = output / POOL_ARCHIVE
    with tempfile.TemporaryDirectory(dir=output) as temp:
        candidate = Path(temp) / POOL_ARCHIVE
        subprocess.run(
            ["git", "archive", "--format=zip", "--prefix=pool-r2/", f"--mtime={POOL_ARCHIVE_DATE}",
             f"--output={candidate}", "HEAD:pool-r2"],
            cwd=ROOT, check=True, timeout=20,
        )
        with zipfile.ZipFile(candidate) as archive:
            prefix = "pool-r2/"
            expected = set(archive.namelist()) - {prefix, prefix + "SHA256SUMS.txt"}
            verified = set()
            for line in archive.read(prefix + "SHA256SUMS.txt").decode("ascii").splitlines():
                digest, name = line.split()
                name = prefix + name.removeprefix("./")
                if name not in expected or name in verified or not re.fullmatch(r"[a-f0-9]{64}", digest):
                    raise ValueError("Invalid public pool kit checksum listing")
                if hashlib.sha256(archive.read(name)).hexdigest() != digest:
                    raise ValueError(f"Public pool kit checksum differs: {name}")
                verified.add(name)
            if verified != expected:
                raise ValueError("Public pool kit checksum listing omits expected members")
        candidate.replace(result)
    return result


def prepare_release(output):
    release = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not (
        release["schema"] == "lkct-node-release-v1"
        and release["coin"] == "LKCT"
        and release["tag"] == "v1.2-operator-pq-100000"
        and release["activation_height"] == 100000
        and release["protocol_version"] == 17
        and release["make_latest"] is False
        and len(release["assets"]) == len({asset["name"] for asset in release["assets"]}) == 2
    ):
        raise ValueError("Unrecognized LKCT operator release manifest")
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        raise ValueError("Use an empty working directory for release verification")
    opener = urllib.request.build_opener(MIRROR["RestrictedRedirect"]("LKCT"))
    files = [fetch_asset(opener, output, asset) for asset in release["assets"]]
    kit = build_public_pool_kit(output)
    files.append(kit)
    release["pool_kit"] = {"name": kit.name, "bytes": kit.stat().st_size, "sha256": MIRROR["sha256"](kit)}
    (output / "release-manifest.json").write_text(json.dumps(release, indent=2) + "\n", encoding="utf-8")
    (output / "SHA256SUMS.txt").write_text(
        "".join(f"{MIRROR['sha256'](path)}  {path.name}\n" for path in sorted(files)),
        encoding="ascii",
    )
    return release


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--commit")
    args = parser.parse_args()
    if args.publish:
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, timeout=10).strip()
        if not args.commit or args.commit != head:
            parser.error("Publishing requires the exact checked-out commit SHA")
    release = prepare_release(args.output.resolve())
    if args.publish:
        MIRROR["publish"](release, args.output, ROOT / "operator-releases/PQ-100000.md", args.commit)
    print(json.dumps({"tag": release["tag"], "node_archives_verified": len(release["assets"]),
                      "pool_kit": release["pool_kit"], "published": args.publish}))


if __name__ == "__main__":
    main()
