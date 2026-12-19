#!/usr/bin/env python3
"""シンプルなToDo管理CLI。データは todo.json に保存されます。"""
import argparse
import json
from pathlib import Path

DB = Path("todo.json")


def load():
    return json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else []


def save(items):
    DB.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    p = argparse.ArgumentParser(description="シンプルなToDo CLI")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="タスクを追加")
    a.add_argument("text")
    sub.add_parser("list", help="一覧表示")
    d = sub.add_parser("done", help="完了にする")
    d.add_argument("number", type=int)
    args = p.parse_args()

    items = load()
    if args.cmd == "add":
        items.append({"text": args.text, "done": False})
        save(items)
        print(f"追加しました: {args.text}")
    elif args.cmd == "list":
        for i, t in enumerate(items, 1):
            print(f"{i}. [{'x' if t['done'] else ' '}] {t['text']}")
    elif args.cmd == "done":
        if not 1 <= args.number <= len(items):
            raise SystemExit("番号が正しくありません")
        items[args.number - 1]["done"] = True
        save(items)
        print("完了にしました")


if __name__ == "__main__":
    main()
