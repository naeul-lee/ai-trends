#!/usr/bin/env python3
"""글의 분량과 최근 7일 링크 재사용을 검사한다.

분량에는 front matter 와 링크 주소를 세지 않는다. 주간 정리 글은 링크를 검사하지 않는다.
"""
import re
import sys
from datetime import date, timedelta
from pathlib import Path

LIMIT = 2000
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")

post = Path(sys.argv[1])
text = post.read_text(encoding="utf-8")
body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
length = len(re.sub(r"\]\([^)]*\)", "]", body).strip())
print(f"분량: {length}자 / {LIMIT}자")

reused = []
if not post.stem.endswith("-weekly"):
    day = date.fromisoformat(post.name[:10])
    links = set(LINK.findall(body))
    for n in range(1, 8):
        old = post.parent / f"{day - timedelta(days=n)}-ai-trends.md"
        if old.is_file():
            for url in sorted(links & set(LINK.findall(old.read_text(encoding="utf-8")))):
                reused.append(f"{url} ({old.name[:10]})")
print("재사용한 링크:", ", ".join(reused) or "없음")
sys.exit(length > LIMIT or bool(reused))
