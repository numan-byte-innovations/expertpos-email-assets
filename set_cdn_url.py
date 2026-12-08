#!/usr/bin/env python3
"""Expert POS email: image link (ASSET_URL) ar unsubscribe tag boshay. Design e kono change kore na.
Usage: python3 set_cdn_url.py <source_folder> <output_folder> <cdn_base_url> [unsubscribe_tag]
"""
import sys, pathlib
src, out, base = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3].rstrip("/")
unsub = sys.argv[4] if len(sys.argv) > 4 else "{{ unsubscribe }}"
out.mkdir(parents=True, exist_ok=True)
for f in sorted(list(src.glob("*.txt")) + list(src.glob("*.html"))):
    html = f.read_text(encoding="utf-8")
    new = html.replace("ASSET_URL", base).replace("{{unsubscribe_url}}", unsub)
    (out / (f.stem + ".html")).write_text(new, encoding="utf-8")
    print(f"{f.stem}.html  ok  (images -> {base})")
