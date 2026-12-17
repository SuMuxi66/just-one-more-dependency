"""Just One More Dependency - make.fun entry."""
import os
LINE='I need just one more dependency: a tiny package that explains to the other 4,000 why they were installed.'
assert 1 <= len(LINE) <= 280 and "\n" not in LINE
os.makedirs("/output",exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(LINE+"\n")
