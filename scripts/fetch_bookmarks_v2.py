#!/usr/bin/python3
# XのブックマークをPlaywrightで収集し、週次統合mdファイルとして保存するスクリプト（v2）
# v1との違い: 個別ファイルなし・GDriveアップロードなし・~/test2/bookmarks/に出力

import json
import os
import sys
import time
import re
from pathlib import Path
from datetime import datetime, timezone

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout


# ===== 設定 =====

def get_config_dir():
    """設定ディレクトリを返す（v1と共有）"""
    if os.name == 'nt':
        return Path(os.environ['USERPROFILE']) / '.x-bookmark-sync'
    else:
        return Path.home() / '.x-bookmark-sync'


def load_config():
    """設定ファイルを読み込む（v1と同じconfig.jsonを使用）"""
    config_dir = get_config_dir()
    config_path = config_dir / 'config.json'

    if not config_path.exists():
        print(f"設定ファイルが見つかりません: {config_path}")
        sys.exit(1)

    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    config['session_file'] = str(config_dir / 'session.json')
    # v2専用のprocessed_idsファイル（v1と独立して管理）
    config['processed_ids_file'] = str(config_dir / 'processed_ids_v2.json')

    if not Path(config['session_file']).exists():
        print("エラー: セッションファイルが見つかりません。")
        print("save_session.py を実行してXにログインしてください。")
        sys.exit(1)

    return config


def load_processed_ids(config):
    """v2の処理済みツイートIDを読み込む"""
    path = Path(config['processed_ids_file'])
    if path.exists():
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return set(data.get('processed_ids', []))
    return set()


def save_processed_ids(config, processed_ids):
    """v2の処理済みツイートIDを保存する"""
    path = Path(config['processed_ids_file'])
    data = {
        'last_run': datetime.now().isoformat(),
        'processed_ids': list(processed_ids)
    }
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ===== 統合mdファイルとして保存 =====

def save_as_markdown(bookmarks, output_dir):
    """全ブックマークを1つのmdファイルに保存して、ファイルパスを返す"""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    if not bookmarks:
        return None

    # ファイル名: bookmarks_MMDD-MMDD.md（最古〜最新の日付）
    dates = [b['date'][:10] for b in bookmarks if b['date']]
    if dates:
        date_min = min(dates).replace('-', '')[4:]  # MMDD
        date_max = max(dates).replace('-', '')[4:]  # MMDD
        filename = f"bookmarks_{date_min}-{date_max}.md"
    else:
        filename = f"bookmarks_{datetime.now().strftime('%m%d')}.md"

    filepath = output_path / filename

    # ヘッダー
    period_start = min(dates) if dates else ''
    period_end = max(dates) if dates else ''
    lines = [
        f"# Xブックマーク {period_start} 〜 {period_end}",
        "",
        f"- **対象期間:** {period_start} 〜 {period_end}",
        f"- **総件数:** {len(bookmarks)}件",
        "",
        "---",
        "",
    ]

    # ブックマーク本文（収集順に羅列）
    for i, b in enumerate(bookmarks, 1):
        lines.append(f"## {i}. @{b['username']}（{b['date']}）")
        lines.append("")
        lines.append(f"**URL:** {b['url']}")
        lines.append("")
        if b['text']:
            lines.append(b['text'])
        lines.append("")
        lines.append("---")
        lines.append("")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    return filepath


# ===== 画面の読み取り（2026-12 の X の画面変更に対応） =====
# 部品の目印（data-testid）が画面から無くなったため、投稿の枠（article）とリンクの形で見分ける。
# 引用された投稿は枠の中の枠（article article）に入るので、外側の枠だけを投稿として数える。

class PageLayoutError(Exception):
    """X の画面を読み取れないとき（新着0件と取り違えないために分ける）"""


# 一覧にある投稿のリンク（/ユーザー名/status/番号）を、上から順に返す
LIST_JS = """() => [...document.querySelectorAll('article')]
    .filter(a => !a.parentElement.closest('article'))
    .map(a => [...a.querySelectorAll('a[href*="/status/"]')].find(l => l.closest('article') === a))
    .filter(l => l)
    .map(l => l.getAttribute('href'))"""

# 投稿のページから、本文・引用先・外部リンクを読み取る
DETAIL_JS = """(id) => {
    const main = [...document.querySelectorAll('article')].find(a =>
        !a.parentElement.closest('article') &&
        [...a.querySelectorAll('a[href]')].some(l =>
            l.closest('article') === a && new RegExp('/(status|article)/' + id + '([/?]|$)').test(l.getAttribute('href'))));
    if (!main) return null;
    const own = sel => [...main.querySelectorAll(sel)].filter(e => e.closest('article') === main);

    // 長文の記事は見出し（h1）から始まる。末尾の投稿時刻（例「14:21 · 2026年12月10日」）より後ろは除く
    const title = own('h1')[0];
    let type = 'tweet', text = '', body = null;
    if (title) {
        type = 'x_article';
        const all = main.innerText;
        text = all.slice(Math.max(all.indexOf(title.innerText), 0));
        const end = text.search(/\\n[^\\n]*\\d{1,2}:\\d{2}[^\\n]* · [^\\n]*\\d{4}/);
        if (end > 0) text = text.slice(0, end);
    } else {
        // 本文は言語の印（lang）が付いた欄。翻訳の表示中は印が無いので、リンクの外で一番長い欄を使う
        const blocks = own('div[dir="auto"]').filter(e => !e.closest('a, button'));
        body = blocks.find(e => e.hasAttribute('lang')) ||
            blocks.sort((x, y) => y.innerText.length - x.innerText.length)[0] || null;
        text = body ? body.innerText : '';
        // 題名が見出し（h1）でない長文の記事は、本文が内側の枠に入る。空なら一番長い枠を使う
        if (!text.trim()) {
            const inner = [...main.querySelectorAll('article')].sort((x, y) => y.innerText.length - x.innerText.length)[0];
            const all = (inner || main).innerText;
            if (all.length >= 500) { type = 'x_article'; text = all; }
        }
    }

    const quote = own('a[href*="/status/"]').find(l => l.parentElement.getAttribute('role') === 'link');
    const card = type === 'tweet' && own('a[href^="http"]').find(l =>
        !(body && body.contains(l)) && !/(^|\\.)(x|twitter)\\.com$/.test(new URL(l.href).hostname));
    return {
        type, text: text.trim(),
        quote: quote ? quote.getAttribute('href') : '',
        card: card ? card.href : '',
    };
}"""


def date_from_id(tweet_id):
    """投稿の番号から投稿日時（UTC）を計算する（画面の日付は「12月16日」までで、時刻が無いため）"""
    return datetime.fromtimestamp(((int(tweet_id) >> 22) + 1288834974657) / 1000, tz=timezone.utc)


def read_post(page, url):
    """投稿のページを開いて、本文・引用先・外部リンクを返す（読み取れなければ None）"""
    tweet_id = re.search(r'/status/(\d+)', url).group(1)
    page.goto(url, wait_until='domcontentloaded', timeout=30000)
    page.wait_for_selector('article', timeout=15000)

    # 自動で翻訳されているときは、原文に戻す（「さらに表示」があれば開く）
    main = page.locator(f'article:has(a[href*="/{tweet_id}"])').first
    for label in ('原文を表示', 'Show original', 'さらに表示', 'Show more'):
        button = main.get_by_role('button', name=label, exact=True)
        if button.count() > 0:
            try:
                button.first.click(timeout=3000)
                button.first.wait_for(state='hidden', timeout=3000)
            except Exception:
                pass

    return page.evaluate(DETAIL_JS, tweet_id)


# ===== Playwrightでブックマーク収集 =====

def fetch_bookmarks(config, processed_ids, max_bookmarks=None, from_date=None, to_date=None):
    """未処理のブックマークを取得して返す

    Args:
        processed_ids: 処理済みツイートIDのset
        max_bookmarks: 取得上限件数（--limit用）
        from_date: 取得開始日時（--from用）
        to_date:   取得終了日時（--to用）
    """
    session_file = config['session_file']
    bookmarks = []

    # 期間指定モードかどうか
    date_range_mode = from_date is not None or to_date is not None

    # v2の収集開始日（これより古いブックマークは永久に無視）
    V2_START_DATE = datetime(2026, 4, 6, tzinfo=timezone.utc)

    # 安全網: 30日以上前は対象外
    cutoff_date = datetime.now(timezone.utc).replace(
        hour=0, minute=0, second=0, microsecond=0
    )
    from datetime import timedelta
    cutoff_date = cutoff_date - timedelta(days=30)

    # V2_START_DATEと30日前の新しい方を下限として使用
    cutoff_date = max(cutoff_date, V2_START_DATE)

    with sync_playwright() as p:
        # 実行環境ごとにChromiumのパスを切り替える
        # リモート環境ではプリインストール済みのChromiumを使い、
        # 無ければPlaywright既定（ローカルの ~/.cache/ms-playwright/）に任せる
        remote_chromium = '/opt/pw-browsers/chromium'
        if os.path.exists(remote_chromium):
            browser = p.chromium.launch(headless=True, executable_path=remote_chromium)
        else:
            # 簡易版（headless shell）は X に拒否される（403）ため、通常版を画面なしで使う
            browser = p.chromium.launch(headless=True, channel='chromium')
        context = browser.new_context(
            storage_state=session_file,
            viewport={'width': 1280, 'height': 900},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )
        page = context.new_page()

        try:
            print("ブックマークページに移動中...")
            page.goto('https://x.com/i/bookmarks', wait_until='domcontentloaded', timeout=60000)
            time.sleep(3)

            if 'login' in page.url or 'flow' in page.url:
                print("エラー: セッションが切れています。save_session.py を再実行してください。")
                browser.close()
                sys.exit(1)

            # 投稿の枠が1つも読めないのは画面の変更か拒否。新着0件として終わらせない
            try:
                page.wait_for_function(f"() => ({LIST_JS})().length > 0", timeout=30000)
            except PlaywrightTimeout:
                raise PageLayoutError(f"ブックマークの一覧を読み取れません（{page.url}）")

            print("ログイン確認OK。ブックマーク収集中...")

            seen_ids = set()
            prev_seen = 0
            scroll_attempts = 0
            max_scrolls = 10  # 新しい投稿が続けて出てこない回数の上限
            reached_cutoff = False
            known_run = 0        # 収集済みの投稿が続いた数
            KNOWN_STOP = 15      # 続けて15件が収集済みなら、そこから下に新着は無いとみなす

            while scroll_attempts < max_scrolls and not reached_cutoff and \
                    (max_bookmarks is None or len(bookmarks) < max_bookmarks):
                hrefs = page.evaluate(LIST_JS)

                for href in hrefs:
                    try:
                        match = re.match(r'(?:https://x\.com)?/([^/]+)/status/(\d+)', href)
                        if not match:
                            continue
                        tweet_username, tweet_id = match.groups()

                        if tweet_id in seen_ids:
                            continue
                        seen_ids.add(tweet_id)

                        dt = date_from_id(tweet_id)
                        tweet_date = dt.strftime('%Y-%m-%d %H:%M:%S')

                        # 停止判定
                        if dt:
                            # 安全網: 30日より古ければ必ず停止
                            # 通常の収集では止めない（古い投稿を新しくブックマークしても拾うため）
                            if dt < cutoff_date and (date_range_mode or max_bookmarks is not None):
                                reached_cutoff = True
                                break

                            if date_range_mode:
                                # 期間指定モード: --to より新しければスキップ、--from より古ければ停止
                                if to_date and dt > to_date:
                                    continue
                                if from_date and dt < from_date:
                                    reached_cutoff = True
                                    break
                            elif max_bookmarks is None:
                                # 通常モード: 処理済みIDが出たら停止
                                if tweet_id in processed_ids:
                                    known_run += 1
                                    if known_run >= KNOWN_STOP:
                                        reached_cutoff = True
                                        break
                                    continue
                                known_run = 0
                            # --limit指定時は処理済みIDがあっても停止しない（phase2でスキップ）

                        # 件数上限に達したら即停止
                        if max_bookmarks is not None and len(bookmarks) >= max_bookmarks:
                            reached_cutoff = True
                            break

                        tweet_url = f"https://x.com/{tweet_username}/status/{tweet_id}"
                        bookmarks.append({
                            'id': tweet_id,
                            'username': tweet_username,
                            'text': '',
                            'date': tweet_date,
                            'url': tweet_url
                        })

                    except Exception:
                        continue

                print(f"  収集済み: {len(bookmarks)}件 (確認: {len(seen_ids)}件)", end='\r')

                page.evaluate("window.scrollBy(0, window.innerHeight * 0.8)")
                # 次の投稿が読み込まれるまで待つ（増えなければ次へ進む）
                try:
                    page.wait_for_function(
                        f"last => ({LIST_JS})().at(-1) !== last",
                        arg=hrefs[-1] if hrefs else None, timeout=3000)
                except PlaywrightTimeout:
                    pass

                new_seen = len(seen_ids)
                if new_seen == prev_seen:
                    scroll_attempts += 1
                else:
                    scroll_attempts = 0
                    prev_seen = new_seen

            print(f"\nフェーズ1完了: {len(bookmarks)}件収集")

            # ===== フェーズ2: 詳細ページから全文取得 =====
            new_bookmarks = [b for b in bookmarks if b['id'] not in processed_ids]
            print(f"詳細ページから本文取得中... ({len(new_bookmarks)}件)")

            for i, bookmark in enumerate(new_bookmarks):
                try:
                    tweet_id = bookmark['id']
                    print(f"  [{i+1}/{len(new_bookmarks)}] {bookmark['url']}", end='\r')
                    post = read_post(page, bookmark['url'])
                    if not post:
                        continue
                    bookmark['text'] = post['text']

                    # 引用ツイート取得
                    if post['quote']:
                        try:
                            quoted_url = 'https://x.com' + post['quote']
                            print(f"\n    → 引用ツイート: {quoted_url[:60]}", end='')
                            quoted = read_post(page, quoted_url)
                            if quoted and len(quoted['text']) >= 30:
                                bookmark['text'] += f"\n\n--- 引用ツイート ({quoted_url}) ---\n" + quoted['text']
                        except Exception as e:
                            print(f"\n    引用ツイートを取得できません: {type(e).__name__}", end='')

                    # 外部リンク取得（twclid 付きは広告なので除く）
                    if post['card'] and 'twclid' not in post['card']:
                        try:
                            card_url = post['card']
                            print(f"\n    → 外部リンク: {card_url[:60]}", end='')
                            ext_page = context.new_page()
                            try:
                                ext_page.goto(card_url, wait_until='domcontentloaded', timeout=15000)
                                time.sleep(2)
                                ext_text = ext_page.evaluate("""() => {
                                    const selectors = ['article', 'main', '#content', '.content', 'body'];
                                    for (const sel of selectors) {
                                        const el = document.querySelector(sel);
                                        if (el && el.innerText.length > 200) return el.innerText;
                                    }
                                    return '';
                                }""")
                                if ext_text and len(ext_text) >= 100:
                                    bookmark['text'] = (bookmark.get('text') or '') + \
                                        f"\n\n--- 外部リンク ({ext_page.url}) ---\n" + ext_text[:5000]
                            except Exception:
                                pass
                            finally:
                                ext_page.close()
                        except Exception:
                            pass

                except Exception as e:
                    print(f"\n    本文を取得できません: {type(e).__name__}", end='')

            # 本文が空のままの投稿を名指しで知らせる（黙って空で保存しない）
            empty = [b['url'] for b in new_bookmarks if not b['text']]
            print(f"\n本文取得完了（{len(new_bookmarks) - len(empty)}/{len(new_bookmarks)}件）")
            for url in empty:
                print(f"  本文なし: {url}")

        except Exception as e:
            print(f"エラー: {e}")
            browser.close()
            raise

        browser.close()

    return bookmarks


# ===== メイン =====

def main():
    import argparse
    from datetime import timezone

    parser = argparse.ArgumentParser(description='Xブックマークを週次mdファイルとして保存する（v2）')
    parser.add_argument('--limit', type=int, default=None,
                        help='取得上限件数（テスト・初回用）例: --limit 10')
    parser.add_argument('--from', dest='from_date', default=None,
                        help='取得開始日（期間指定）例: --from 2026-04-06')
    parser.add_argument('--to', dest='to_date', default=None,
                        help='取得終了日（期間指定）例: --to 2026-04-06')
    args = parser.parse_args()

    # 日付文字列をdatetimeに変換
    from_dt = None
    to_dt = None
    if args.from_date:
        from_dt = datetime.strptime(args.from_date, '%Y-%m-%d').replace(tzinfo=timezone.utc)
    if args.to_date:
        to_dt = datetime.strptime(args.to_date, '%Y-%m-%d').replace(
            hour=23, minute=59, second=59, tzinfo=timezone.utc)

    print("=== X Bookmark 週次収集ツール v2 ===\n")

    config = load_config()

    # 出力先: ~/test2/bookmarks/
    script_dir = Path(__file__).parent.parent  # ~/test2/
    output_dir = script_dir / 'bookmarks'

    processed_ids = load_processed_ids(config)
    print(f"v2処理済み件数: {len(processed_ids)}件\n")

    # モード表示
    if from_dt or to_dt:
        print(f"【期間指定モード】 {args.from_date or '制限なし'} 〜 {args.to_date or '制限なし'}\n")
    elif args.limit:
        print(f"【件数制限モード】 最大{args.limit}件\n")
    else:
        print("【通常モード】 処理済みIDが出たら自動停止\n")

    # ブックマーク収集
    try:
        all_bookmarks = fetch_bookmarks(
            config,
            processed_ids=processed_ids,
            max_bookmarks=args.limit,
            from_date=from_dt,
            to_date=to_dt
        )
    except PageLayoutError as e:
        print(f"収集失敗: {e}")
        print("新着0件ではありません。X の画面の変更か、アクセスの拒否が考えられます。")
        sys.exit(2)

    # 新着のみ抽出
    new_bookmarks = [b for b in all_bookmarks if b['id'] not in processed_ids]
    print(f"\n新着: {len(new_bookmarks)}件")

    if not new_bookmarks:
        print("新着ブックマークはありません。終了します。")
        # 何もなければ終了（スケジュール実行で新着なし時は静かに終わる）
        return

    # 統合mdファイルとして保存
    print("統合mdファイルを作成中...")
    filepath = save_as_markdown(new_bookmarks, output_dir)
    print(f"保存完了: {filepath}")

    # 処理済みIDを更新
    new_ids = {b['id'] for b in new_bookmarks}
    processed_ids.update(new_ids)
    save_processed_ids(config, processed_ids)

    # スキルがこのパスを読み取ってインデックス作成・GDriveアップロードを行う
    print(f"\nOUTPUT_FILE:{filepath}")


if __name__ == '__main__':
    main()
