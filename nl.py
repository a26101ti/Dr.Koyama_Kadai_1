#!/usr/bin/env python3
import sys

def read_lines():
    # ファイル名が指定されていればファイルから読む
    if len(sys.argv) > 1:
        filename = sys.argv[1]
        try:
            with open(filename, "r", encoding="utf-8") as f:
                return f.readlines()
        except IOError:
            print(f"Error: cannot open file '{filename}'", file=sys.stderr)
            sys.exit(1)
    # 指定がなければ標準入力から読む
    return sys.stdin.readlines()

def main():
    lines = read_lines()
    for i, line in enumerate(lines, start=1):
        # 行番号 + 半角スペース + 行内容
        print(f"{i} {line.rstrip()}")

if __name__ == "__main__":
    main()
