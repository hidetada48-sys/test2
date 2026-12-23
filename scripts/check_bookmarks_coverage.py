#!/usr/bin/python3
# X のブックマーク一覧と保存済みファイルを照合し、漏れを名指しする（2026-12-23 専務承認）
# 結果は bookmarks/.last_check.json に残す。render_html.py はこの記録が無い・古い・漏れありなら分析レポートを作らない
# 使い方：python3 scripts/check_bookmarks_coverage.py（Windows は python）／漏れがあれば終了番号1

import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_bookmarks_v2 as fetch
from playwright.sync_api import sync_playwright

BOOKMARKS = Path(__file__).resolve().parent.parent / 'bookmarks'
RECORD = BOOKMARKS / '.last_check.json'
TARGET = 60      # 一覧の上から確かめる件数
TIME_LIMIT = 60  # 一覧をたどる時間の上限（秒）


def saved_ids():
    """保存済みファイルにある投稿の番号を集める"""
    ids = set()
    for p in BOOKMARKS.glob('bookmarks_[0-9]*.md'):
        ids |= set(re.findall(r'^\*\*URL:\*\* https://x\.com/[^/]+/status/(\d+)', p.read_text(encoding='utf-8'), re.M))
    return ids


def list_posts(session_file):
    """X のブックマーク一覧を上から順に返す"""
    posts = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, channel='chromium')
        page = browser.new_context(
            storage_state=session_file, viewport={'width': 1280, 'height': 900},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36').new_page()
        page.goto('https://x.com/i/bookmarks', wait_until='domcontentloaded', timeout=60000)
        page.wait_for_function(f"() => ({fetch.LIST_JS})().length > 0", timeout=30000)
        start, idle = time.time(), 0
        while len(posts) < TARGET and idle < 8 and time.time() - start < TIME_LIMIT:
            before = len(posts)
            for href in page.evaluate(fetch.LIST_JS):
                m = re.search(r'/([^/]+)/status/(\d+)', href)
                if m and m.groups() not in posts:
                    posts.append(m.groups())
            idle = idle + 1 if len(posts) == before else 0
            page.evaluate("window.scrollBy(0, window.innerHeight * 0.8)")
            time.sleep(0.7)
        browser.close()
    return posts


def main():
    RECORD.unlink(missing_ok=True)  # 途中で失敗したとき、前の合格の記録が残らないようにする
    try:
        posts = list_posts(fetch.load_config()['session_file'])
    except Exception as e:
        print(f"照合失敗：X の一覧を読めません（{type(e).__name__}）。漏れ0件ではありません")
        sys.exit(2)
    saved = saved_ids()
    missing = [f"https://x.com/{u}/status/{i}" for u, i in posts if i not in saved]
    now = datetime.now()
    RECORD.write_text(json.dumps({'checked_at': now.isoformat(), 'listed': len(posts), 'missing': missing},
                                 ensure_ascii=False, indent=2), encoding='utf-8')
    for url in missing:
        print(f"保存されていない投稿：{url}")
    print(f"- 収集した時刻：{now.month}月{now.day}日 {now:%H:%M}（一覧の上から{len(posts)}件と照合・漏れ{len(missing)}件）")
    sys.exit(1 if missing else 0)


if __name__ == '__main__':
    main()
