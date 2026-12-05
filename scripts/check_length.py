#!/usr/bin/env python3
"""글 본문 길이를 검사한다. front matter 와 링크 주소는 세지 않는다."""
import re
import sys
from pathlib import Path

LIMIT = 2000

text = Path(sys.argv[1]).read_text(encoding="utf-8")
body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
body = re.sub(r"\]\([^)]*\)", "]", body)
length = len(body.strip())
print(f"{length}자 / {LIMIT}자")
sys.exit(length > LIMIT)
