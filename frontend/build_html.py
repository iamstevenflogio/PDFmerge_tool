#!/usr/bin/env python3
"""
Build script that inlines JS libraries into template.html to produce index.html.
"""

import base64
import os
import re

FRONTEND_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(FRONTEND_DIR, "template.html")
OUTPUT = os.path.join(FRONTEND_DIR, "index.html")
LIBS_DIR = os.path.join(FRONTEND_DIR, "libs")

LIBRARY_MAP = {
    "pdf-lib.min.js": os.path.join(LIBS_DIR, "pdf-lib.min.js"),
    "jszip.min.js": os.path.join(LIBS_DIR, "jszip.min.js"),
    "pdf.min.js": os.path.join(LIBS_DIR, "pdf.min.js"),
    "pdf.worker.min.js": os.path.join(LIBS_DIR, "pdf.worker.min.js"),
}


def build():
    with open(TEMPLATE, "r", encoding="utf-8") as f:
        html = f.read()

    for lib_name, lib_path in LIBRARY_MAP.items():
        placeholder = f"/* INLINE: {lib_name} */"
        if placeholder not in html:
            print(f"WARNING: placeholder '{placeholder}' not found in template")
            continue
        with open(lib_path, "r", encoding="utf-8") as lf:
            lib_content = lf.read()
        # The worker is embedded inside a JS string (base64 encoded)
        # to avoid any escaping issues with template literals.
        if lib_name == "pdf.worker.min.js":
            lib_content = base64.b64encode(lib_content.encode("utf-8")).decode("ascii")
        html = html.replace(placeholder, lib_content)
        print(f"Inlined {lib_name} ({len(lib_content)//1024}KB)")

    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(html)

    size_kb = os.path.getsize(OUTPUT) // 1024
    print(f"\nWrote {OUTPUT} ({size_kb}KB)")


if __name__ == "__main__":
    build()
