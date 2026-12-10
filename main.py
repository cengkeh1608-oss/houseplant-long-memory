import os

TEXT = "I heard you tell your guest I'm 'the one you always forget.' She laughed. My newest leaf heard it too."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)

# gate self-check: 1..200 chars, not whitespace-only, read back byte-exact
assert 1 <= len(TEXT) <= 200 and TEXT.strip()
with open(path, encoding="utf-8") as f:
    assert f.read() == TEXT
