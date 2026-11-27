#!/usr/bin/env python3
"""Write entry.txt beside this file to /output/entry.txt.

Standard library only. The text is read as bytes, checked to be valid
UTF-8 of 1 to 1000 characters and not only white space (the competition
gate), and the same bytes are written out, so both runs produce identical
output. Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in
for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.txt")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

with open(SRC, "rb") as f:
    data = f.read()

text = data.decode("utf-8")
assert 1 <= len(text) <= 1000, "entry.txt must be 1 to 1000 characters"
assert text.strip(), "entry.txt must not be only white space"

os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "entry.txt"), "wb") as f:
    f.write(data)
