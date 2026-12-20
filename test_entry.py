#!/usr/bin/env python3
"""Local gate checks for the guilty-cat entry (11 checks, 100/100 to pass).

Run: python3 test_entry.py
"""
import hashlib
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parent
OUT = Path("/tmp/guilty-cat-test-output")

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok), detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


def main():
    # 1. entry.png exists
    entry = ROOT / "entry.png"
    check("entry.png exists", entry.is_file())
    # 2. valid PNG header
    head = entry.read_bytes()[:33]
    check("PNG signature", head[:8] == b"\x89PNG\r\n\x1a\n")
    # 3. dimensions 1024x1024
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    check("dimensions 1024x1024", (w, h) == (1024, 1024), f"got {w}x{h}")
    # 4. size <= 1 MiB
    size = entry.stat().st_size
    check("size <= 1 MiB", size <= 1_048_576, f"{size} bytes")
    # 5. main.py is stdlib-only (no third-party imports)
    src = (ROOT / "main.py").read_text()
    imports = [ln.strip() for ln in src.splitlines()
               if ln.strip().startswith(("import ", "from "))]
    banned = [m for m in ("PIL", "numpy", "requests", "cv2")
              if any(m in ln for ln in imports)]
    check("main.py stdlib-only", not banned, f"banned imports: {banned}" if banned else "")
    # 6. main.py runs under grader flags and writes /output/entry.png
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(OUT))
    if OUT.exists():
        for p in OUT.iterdir():
            p.unlink()
    r = subprocess.run([sys.executable, "-P", "-s", "main.py"],
                       cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
    out_png = OUT / "entry.png"
    check("main.py exits 0 under -P -s", r.returncode == 0, r.stderr.strip()[-200:] if r.returncode else "")
    check("main.py writes entry.png", out_png.is_file())
    # 7. output bytes identical to shipped image (deterministic)
    same = out_png.is_file() and out_png.read_bytes() == entry.read_bytes()
    check("output byte-identical to entry.png", same)
    # 8. gen_image.py regenerates the same bytes (deterministic build)
    before = hashlib.sha256(entry.read_bytes()).hexdigest()
    r2 = subprocess.run([sys.executable, "gen_image.py"],
                        cwd=ROOT, capture_output=True, text=True, timeout=120)
    after = hashlib.sha256(entry.read_bytes()).hexdigest()
    check("gen_image.py deterministic", r2.returncode == 0 and before == after)
    # 9. README carries the 3 live make.fun badges as links
    readme = (ROOT / "README.md").read_text()
    slug = "u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d"
    badges = readme.count("make.fun/badge/") >= 3 and f"](https://make.fun/bounty/{slug}" in readme
    check("README has 3 linked make.fun badges", badges)
    # 10. LICENSE present (OSI)
    check("LICENSE present", (ROOT / "LICENSE").is_file())

    passed = sum(1 for _, ok, _ in CHECKS if ok)
    print(f"\n{passed}/{len(CHECKS)} checks passed")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
