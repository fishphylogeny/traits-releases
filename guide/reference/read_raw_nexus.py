#!/usr/bin/env python3
"""Read and verify raw NEXUS v1.0.0. Python 3.8+, standard library only."""
import argparse
import codecs
import hashlib
import json
from pathlib import Path
import re
import sys


def child(root, relative):
    if not isinstance(relative, str) or not re.fullmatch(
        r"v1/[a-z-]+/[a-f0-9-]{36}\.(nex|json)", relative
    ):
        raise ValueError("Invalid member path: %r" % relative)
    result = root
    for component in relative.split("/"):
        result = result / component
        if result.is_symlink():
            raise ValueError("Symlink in member path: " + relative)
    if not result.is_file():
        raise ValueError("Missing member: " + relative)
    return result


def verify_file(path, expected, nexus=False):
    digest = hashlib.sha256()
    decoder = codecs.getincrementaldecoder("utf-8")()
    with path.open("rb") as stream:
        first = stream.read(8)
        if nexus and not first.startswith(b"#NEXUS\n"):
            raise ValueError("Missing NEXUS header in " + str(path))
        block = first
        while block:
            digest.update(block)
            decoder.decode(block)
            block = stream.read(65536)
        decoder.decode(b"", final=True)
    if digest.hexdigest() != expected:
        raise ValueError("SHA-256 mismatch in " + str(path))


def entries(package):
    root = package / "raw NEXUS"
    inventory = root / "inventory.json"
    if root.is_symlink() or inventory.is_symlink() or not inventory.is_file():
        raise ValueError("Missing or unsafe raw NEXUS/inventory.json")
    index = json.loads(inventory.read_text(encoding="utf-8"))
    if (index["format"], index["version"]) != ("org.fishphylogeny.raw-nexus", "1.0.0"):
        raise ValueError("Unsupported inventory format or version")
    seen = set()
    for item in index["entries"]:
        for name, digest in [("path", "sha256"), ("metadataPath", "metadataSHA256")]:
            if item[name] in seen:
                raise ValueError("Repeated inventory member")
            seen.add(item[name])
            p = child(root, item[name])
            verify_file(p, item[digest], nexus=name == "path")
        yield item, root / item["path"]
    for omission in index["omissions"]:
        print("Omitted: " + json.dumps(omission, ensure_ascii=False), file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    for entry, path in entries(args.package):
        print(json.dumps({"id":entry["id"], "kind":entry["kind"], "name":entry["name"],
                          "path":entry["path"], "notes":entry["notes"]}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit("Cannot read recovery inventory: " + str(exc))
