"""Package CI artifacts without publishing. Run from repo root after git archive."""
import argparse
import hashlib
import re
import zipfile
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()

def write_zip(path, entries):
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for name, data in sorted(entries.items()):
            z.writestr(name, data)
        z.writestr("SHA256SUMS.txt", "".join(f"{digest(data)}  {name}\n" for name, data in sorted(entries.items())))
    with zipfile.ZipFile(path) as z:
        if z.testzip() is not None:
            raise ValueError("ZIP CRC check failed")

def notices(root):
    files = {}
    for parent in ("vendor", "crates", "licenses"):
        for p in (root / parent).rglob("*"):
            if p.is_file() and (parent == "licenses" or p.name.lower().startswith(("license", "licence", "copying", "notice", "copyright", "unlicense"))):
                files["third-party/" + p.relative_to(root).as_posix()] = p.read_bytes()
    return files

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dist", type=Path, required=True)
    parser.add_argument("--commit", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.commit):
        parser.error("expected a full git commit SHA")
    root = Path(__file__).resolve().parents[1]
    out = args.dist.resolve()
    source = out / "Smooth-Safe-CI-source.zip"
    with zipfile.ZipFile(source) as z:
        if z.testzip() is not None or not {"LICENSE", "Cargo.lock", "Cargo.toml", "crates/shell/src/main.rs"}.issubset(z.namelist()):
            raise ValueError("Missing or corrupt corresponding source")
    source_hash = digest(source.read_bytes())
    produced = [source]
    for mode in ("Preview", "Safe"):
        binary = out / f"Smooth-{mode}.exe"
        exe = binary.read_bytes()
        if exe[:2] != b"MZ":
            raise ValueError("Not an EXE")
        notice = (
            f"Smooth {mode}; unofficial modified Smooth 0.7.1, GPL-3.0-only.\n"
            f"Upstream fursonek and Smooth contributors; changes dated 2026-12-30.\n"
            f"CI x64 MSVC candidate, unsigned, commit {args.commit}.\n"
            f"Corresponding source: {source.name}, SHA-256 {source_hash}.\n"
            f"EXE SHA-256: {digest(exe)}. No warranty. See LICENSE.txt.\n"
        )
        entries = {binary.name: exe, "LICENSE.txt": (root/"LICENSE").read_bytes(),
                   "NOTICE.txt": notice.encode(), "ATTRIBUTION.md": (root/"NOTICE.md").read_bytes(),
                   "README.md": (root/"release/USAGE.md").read_bytes(),
                   "packages.tsv": (root/"docs/dependencies.tsv").read_bytes(),
                   **notices(root)}
        if mode == "Safe":
            entries["examples/config.toml"] = (root/"examples/config.toml").read_bytes()
        path = out / f"Smooth-{mode}-x64-MSVC-CI.zip"
        write_zip(path, entries)
        produced.append(path)
    (out/"SHA256SUMS.txt").write_text("".join(f"{digest(p.read_bytes())}  {p.name}\n" for p in produced), encoding="utf-8")

if __name__ == "__main__":
    main()
