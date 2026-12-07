"""Read two local UTF-8 texts and print a directional, line-level diff."""
import argparse
import difflib
import sys
from pathlib import Path

MAX_BYTES = 256_000
MAX_LINES = 5_000

def load(path):
    if path.suffix.lower() not in {".md", ".txt"}:
        raise ValueError("仅接受 UTF-8 的 .txt 或 .md 文件；先安全提取文本。")
    with path.open("rb") as file:
        raw = file.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("文本超过 256 KB；先分章节比对。")
    text = raw.decode("utf-8-sig")
    if "\x00" in text:
        raise ValueError("文本包含空字符；请确认导出格式。")
    lines = text.replace("\r\n", "\n").replace("\r", "\n").splitlines(keepends=True)
    if len(lines) > MAX_LINES:
        raise ValueError("文本超过 5000 行；先分章节比对。")
    return lines

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("new", type=Path)
    args = parser.parse_args()
    try:
        old, new = load(args.base), load(args.new)
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(2, f"未完成比对：{error}\n")
    if old == new:
        print("已提取的文本未见逐行差异（统一换行符后）；不包括版式或未提取内容。")
        return
    for line in difflib.unified_diff(old, new, fromfile="基准版", tofile="新版", n=2):
        sys.stdout.write(line)
        if not line.endswith("\n"):
            sys.stdout.write("\n\\ 该行末尾无换行\n")

if __name__ == "__main__":
    main()
