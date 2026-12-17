# Xブックマーク 2026-11-30 〜 2026-12-03

- **対象期間:** 2026-11-30 〜 2026-12-03
- **総件数:** 9件

---

## 1. @claudeai（2026-12-03 18:17:51）

**URL:** https://x.com/claudeai/status/2128554320027066723

Personal Finance in Claude has now rolled out in beta to 100% of Pro, Max, and Ultra users in the US.

--- 引用ツイート (https://x.com/claudeai/status/2118403114890137895) ---
Introducing Personal Finance in Claude, in beta in the US.

Connect the accounts you choose, and Claude answers your money questions in everyday language, from your own balances and transactions. Access is read-only, and Claude can't move, manage, or invest your money.

---

## 2. @ClaudeCode_love（2026-12-02 05:30:00）

**URL:** https://x.com/ClaudeCode_love/status/2127998697632063584

いや、マジでOpus 5.5とGemini 4 Neonが同じ3Dキャラを作った比較やばいな。
海外の投稿者が、同じお手本の3Dモデル1体から2つのAIに女の子のキャラを作らせて、作る過程を上下に並べた動画がこれ。

https://
x.com/Lumitri_x/stat
us/2127435702652588131/video/1
…

最初に見た瞬間、「作り方からして別物じゃん」ってなったわ。

Opus 5.5の作り方がマジで彫刻
・粘土の玉を434個置いて、まず大まかな形を出す
・肉付けを3回、細部の作り込みを4回、色塗りを2回と重ねる
・最後に一周回して、お手本と横に並べて見せる

つまり「形を積んで終わり」じゃない。お手本に近づくまで何回も重ねてる。

Gemini 4 Neonのほうは、球を22個積んでから、なめらかにして色を塗る流れ。
結果、Opus 5.5はジャケットも靴下も目まで出てて、Neonは投稿者いわく「日なたで溶けたみたい」。

お手本はCC BY 4.0で公開されている3Dモデル1体。同じお手本でも、差がここまで出る。

たまたまの差？違う。
「どこまで作れば完成か」というAIの考え方の差が、見た目にそのまま出た

やはり、3Dを任せるAIは作り方まで見て選ぶ時代！
「どこまでやれば完成か」を先に決めて渡すと仕上がりが変わるのは、Claude Codeの普段の作業でも同じ。
Anthropic社内でのClaude Codeの任せ方は、このベストプラクティスの記事にまとめてます

--- 引用ツイート (https://x.com/ClaudeCode_love/status/2044672857998016940) ---
9割が知らない：Anthropicが内部でやっている Claude Code運用ベストプラクティス大全
8
184
1,684
372万
皆さんClaudeCodeを使っててこんな悩みありませんか？
・Claude Codeのセッションが長くなると、なぜかバカになって回答の質が落ちる
・コマンドって何？違いがよくわからない
・サブエージェントをいつ使えばいいのか判断できない
・コンテキストがぐちゃぐちゃあああ
今、Anthropicの社員であるThariq氏（@trq212）が書いた「Claude Codeのセッション管理と100万トークンコンテキスト」に関する投稿が54万ビューの大バズ中😳
なのでそんな悩みを持たれてるみなさんに、今回はその内容をわかりやすく噛み砕いて解説します👇
元ポストはこちら：https://x.com/trq212/status/2044548257058328723?s=20
■ 𝗰𝗼𝗻𝘁𝗲𝘅𝘁 𝘄𝗶𝗻𝗱𝗼𝘄（コンテキストウィンドウ）の基本
まず前提として、Claude Codeのコンテキストウィンドウは100万トークンです。
コンテキストには以下のすべてが含まれます：
・システムプロンプト
・これまでの会話履歴
・すべてのツール呼び出しとその出力
・読み込まれたファイルの内容
つまり、セッションが長くなればなるほど、このコンテキストにはどんどん情報が積み重なっていきます。
■ 𝗰𝗼𝗻𝘁𝗲𝘅𝘁 𝗿𝗼𝘁（コンテキスト腐敗）とは何か
ここで重要な概念が「コンテキスト腐敗（context rot）」です。
コンテキストが大きくなると、モデルの注意が多くのトークンに分散され、古い・関係ない情報がノイズになって現在のタスクの邪魔をし始めます。
Thariq氏によると、100万トークンモデルでは約30万〜40万トークンあたりからコンテキスト腐敗が観察されるとのこと。ただしこれはタスクに大きく依存するため、厳密なルールではありません。
コンテキストウィンドウはハードカットオフ（上限に達すると強制終了）なので、上限に近づくとこれまでの作業を要約して新しいコンテキストで続行する必要があります。これが「コンパクション」と呼ばれる処理です。
■ 毎ターンが「分岐点」である
Claude Codeが1つのタスクを終えた後、次に何をするか。実はここが最も重要な判断ポイントです。
Thariq氏は5つの選択肢を挙げています：
𝟭. 𝗖𝗼𝗻𝘁𝗶𝗻𝘂𝗲（続行）
同じセッションでそのまま次のメッセージを送る。最も自然な選択肢。
𝟮. /𝗿𝗲𝘄𝗶𝗻𝗱（Esc Escダブルタップ）
過去のメッセージまで戻り、そこからやり直す。それ以降のメッセージはコンテキストから削除される。
𝟯. /𝗰𝗹𝗲𝗮𝗿（新規セッション）
自分で重要な情報をまとめ、まっさらなセッションを開始する。
𝟰. /𝗰𝗼𝗺𝗽𝗮𝗰𝘁（圧縮）
これまでの会話をモデルに要約させ、その要約の上に新しい会話を続ける。
𝟱. 𝗦𝘂𝗯𝗮𝗴𝗲𝗻𝘁𝘀（サブエージェント）
次の作業チャンクを独自のクリーンなコンテキストを持つエージェントに委任し、結果だけを親セッションに返す。
■ 新しいセッションを始めるべきタイミング
100万トークンのコンテキストウィンドウのおかげで、フルスタックアプリをゼロから構築するような長いタスクもより安定して実行できるようになりました。
しかし、コンテキストがまだ余っているからといって、同じセッションを続けるべきとは限りません。
Thariq氏の経験則はシンプルです：
🔥 「新しいタスクを始めるなら、新しいセッションも始めるべき」
ただし例外もあります。たとえば、機能を実装した直後にそのドキュメントを書く場合。新しいセッションを始めるとClaude Codeは先ほど実装したファイルをもう一度読み直す必要があり、遅くてコストもかかります。ドキュメント作成のような「高度な知性を要求しない」タスクなら、多少のコンテキスト汚染を受け入れてそのまま続行する方が効率的です。
■ 𝗿𝗲𝘄𝗶𝗻𝗱 が最も過小評価されている機能
Thariq氏が「良いコンテキスト管理を示す最大の習慣」として挙げたのが、rewindです。
Claude Codeでは、Escキーをダブルタップ（または/rewindコマンド）することで、過去の任意のメッセージまで戻ってやり直せます。その地点より後のメッセージはコンテキストから完全に削除されます。
具体的なシナリオを考えてみましょう：
Claudeが5つのファイルを読み、あるアプローチを試みたが失敗した。
❌ 普通の反応：「それじゃダメだった。代わりにXを試して」
→ 失敗したアプローチの全ログがコンテキストに残り続ける
✅ 良いやり方：ファイル読み込み直後までrewindし、学んだことを含めて再指示
→ 「アプローチAは使わないで。fooモジュールはそれを公開していない。直接Bで行って」
こうすることで、失敗した試行錯誤のトークンがコンテキストから消え、クリーンな状態で再挑戦できます。
さらに「ここから要約して」機能を使えば、Claudeが自分の学びをまとめて「過去の自分から未来の自分へのメモ」を作成することもできます。
■ /𝗰𝗼𝗺𝗽𝗮𝗰𝘁 と /𝗰𝗹𝗲𝗮𝗿 の決定的な違い
セッションが長くなった時、重量を減らす方法は2つ。似ているようで全く違います。
【/compact（圧縮）】
・モデルがこれまでの会話を要約し、履歴をその要約に置き換える
・不可逆（lossy）── 何が重要かはClaudeの判断に委ねられる
・自分で何も書かなくていいが、Claudeが見落とす可能性がある
・指示を渡して方向付けもできる（例：/compact auth refactorに集中して、テストのデバッグは削除して）
【/clear（新規セッション）】
・自分で重要な情報を書き出し、まっさらなセッションを開始
・「リファクタ対象はauth middleware、制約はX、関連ファイルはAとB、アプローチYは除外済み」のように
・手間はかかるが、結果のコンテキストは自分が選んだ情報だけで構成される
どちらを選ぶかは、コントロールと手軽さのトレードオフです。
■ なぜ𝗰𝗼𝗺𝗽𝗮𝗰𝘁が失敗するのか
長時間のセッションを使っていると、compactの品質が極端に悪くなることがあります。
Thariq氏によると、悪いcompactが起きる最大の原因は「モデルが作業の方向性を予測できない時」です。
具体例：
長いデバッグセッションの後にautocompactが発動し、調査内容を要約した。
→ 次のメッセージで「bar.tsのあの警告も直して」と言ったら、デバッグ中心の要約からその警告の情報が抜け落ちていた。
さらに厄介なのは、コンテキスト腐敗によってcompact実行時のモデルが「最も知性が低い状態」にあるということ。つまり、最も正確な要約が必要な瞬間に、最も質の低い要約が生成されるというジレンマです。
100万トークンのコンテキストがある今、余裕のあるうちに自分から/compactを実行し、次にやることの説明を添えるのが最善策です。
■ 𝗦𝘂𝗯𝗮𝗴𝗲𝗻𝘁𝘀（サブエージェント）の使い所
サブエージェントもコンテキスト管理の一形態です。
Claude CodeがAgentツールでサブエージェントを生成すると、そのサブエージェントは独自のクリーンなコンテキストウィンドウを持ちます。必要なだけ作業を行い、結果を要約して親セッションに返します。
判断基準はシンプル：
👀 「このツール出力は後でまた必要か？それとも結論だけあればいいか？」
結論だけでいいなら、サブエージェントに任せるべきです。
Claude Codeは自動的にサブエージェントを呼び出しますが、明示的に指示するのも効果的です：
・「サブエージェントを立ち上げて、このスペックファイルに基づいて作業結果を検証して」
・「サブエージェントで別のコードベースのauth flowの実装方法を読んで要約して。それを参考に同じように実装して」
・「サブエージェントでgitの差分からこの機能のドキュメントを書いて」
中間出力を親コンテキストに持ち込まないことで、コンテキストをクリーンに保てます。
■ まとめ：5つのコンテキスト管理術
Claudeが1ターン終了し、次のメッセージを送る前に必ず判断すべきこと：
1. タスクが変わったか？ → /clear で新規セッション
2. アプローチが失敗したか？ → /rewind でファイル読み込み直後に戻る
3. セッションが長くなってきたか？ → 余裕のあるうちに /compact（方向性を添えて）
4. 大量の中間出力が出る作業か？ → サブエージェントに委任
5. 関連タスクでコンテキストが使えるか？ → そのまま続行
将来的にはClaude自身がこの判断を助けてくれるようになるとのことですが、今はユーザーがこの判断をすることで、Claude Codeの出力品質を大きく向上させることができます。
セッション管理は地味ですが、Claude Codeの体験を根本から変えるスキルです🔥
この記事が少しでも参考になった方へ。
𝗖𝗹𝗮𝘂𝗱𝗲 𝗖𝗼𝗱𝗲 𝗦𝘁𝘂𝗱𝗶𝗼 @ 𝗝𝗮𝗽𝗮𝗻（@ClaudeCode_love）は、
Claude Codeガチ勢3人で運営しているアカウントです。
実務レベルのCLI活用・自動化を毎日発信しています。
現在は上場企業とAIエージェントを共同開発中。
普段の発信内容👇
・Claude CodeやClaudeを活用したリアルなプロダクト開発事例
・Claude Code活用／Vibe Coding／開発トレンドの整理
・海外のClaude Codeに関する最新情報
開発思想から設計、実装、改善まで、
「作って終わり」ではなく動くプロダクトを世に出すところまでを
海外の情報や１次情報をまとめています。
ご関心のある方は、ぜひフォローしてチェックしてみてください👀有益だと思います！

---

## 3. @realdrovex（2026-12-02 10:36:47）

**URL:** https://x.com/realdrovex/status/2128075900604367037

 ANTHROPIC JUST UNVEILED CLAUDE 6.

The next generation of artificial intelligence is here.

And this time, it’s not just about a smarter chatbot.

Meet Claude 6 — Anthropic’s most powerful AI model yet.

What’s new?

→ Next-level reasoning: Solves complex problems that previously required hours of human work.

→ Advanced coding: Builds entire applications, fixes complex bugs and independently manages large-scale development projects.

→ AI Agents: Can plan, execute and complete multi-step tasks with minimal human intervention.

→ Massive context: Understands long-term projects and complex workflows on a much deeper level.

→ Computer Use: Interacts with applications, browsers and operating systems to get real work done.

→ Improved memory: Learns your workflow, adapts to your preferences and becomes a more effective long-term collaborator.

But the biggest change?

Claude 6 doesn’t just help you work.

It actually does the work for you.

The AI race has entered a new era.

*SOON

OpenAI, Google and Anthropic — who’s next?

---

## 4. @ClaudeCode_UT（2026-12-01 12:40:03）

**URL:** https://x.com/ClaudeCode_UT/status/2127744536214659093

これClaude Codeに読み込ませたらスライドデザインがプロ品質に激変した

--- 引用ツイート (https://x.com/ObsidianOtaku/status/2127700922709217472) ---
これマジで欲しかったやつ。
AIにスライドや資料を作らせるときに
「うまい具合にやっといて」でうまくいかないなら、
レイアウトの名前で頼むのがコツ。

・文字がぎっしりで何が言いたいか伝わらない → 「1枚1メッセージで言うことを1つに絞って余白を残して」
・提案書の結論が最後まで出てこない → 「結論ファーストで上の帯に結論を置いて下に根拠を3つ並べて」
・サービスの特徴をだらだら箇条書きにしてしまう → 「特徴を3カラムのカードにして1枚に1つずつ載せて」

AIにそのまま送れる
「資料が読みやすくなるレイアウト12選」を
見本付きで動画にまとめました。

保存して使ってみてください

---

## 5. @xsmryze（2026-11-30 22:53:38）

**URL:** https://x.com/xsmryze/status/2127536559465648403

THIS IS ACTUAL F*CKING GOLD

Anthropic just shared one of the best tricks for Claude Code.

The idea: run Sonnet, Haiku and Opus 5.5 together, each one doing only the job it's best at.

Opus-level judgment on every big call, without paying Opus rates for every routine turn.

You just launch Claude Code like this:

claude --model sonnet --advisor opus

here's the split:

→ Sonnet 5.5 runs the session and writes the code
→ Haiku 5.5 explores files and docs in parallel
→ Opus 5.5 stays on call as advisor for the big calls
→ you stop spending Opus on work that doesn't need it

Opus only steps in at three moments:

→ before a plan locks
→ when the same error shows up twice
→ before calling it done

Sonnet builds. Haiku explores. Opus reviews.

JEV engineering is the same move one layer down: the forks that need no thinker (which file, which tool, retry or stop) go to JEV in milliseconds, and the big models only see the ones that split

the full tree
> Sonnet 5.5 runs the main session and edits code
> search maps the repo on Haiku 5.5
> grep finds call sites on Haiku 5.5
> docs pulls the API reference on Haiku 5.5
> Opus 5.5 on call as advisor, reads the whole transcript when consulted
> JEV routes micro-forks in milliseconds

paste the tree and this prompt into Claude Code ↓

"Rebuild my Claude Code setup around this tree:
1. Run the main session on Sonnet 5.5 with Opus 5.5 as advisor.
2. Create three read-only Haiku 5.5 subagents: search (maps the repo), grep (finds call sites), docs (pulls the API reference).
3. Add one rule to CLAUDE.md: consult the advisor before locking a plan, after the same error twice, and before calling a task done.
4. Route fast deterministic forks (tool choice, path selection, retries) through JEV.
Show me every change as a diff first. No edits until I say go."

↳ 
http://
code.claude.com/docs/en/advisor

save it, you'll use this every single day.

--- 引用ツイート (https://x.com/N01ennn/status/2126433204886515953) ---
same goal, Claude Code vs my AI employee: Viktor caught the bug
10
4
71
21万
i gave one goal from my backlog to Claude Code and to my AI employee, Viktor. same repo, same starting commit, same words.
Claude opened a pull request in about 9 minutes. CI green on the first run.
then Viktor started. before he opened his own pull request, he found that one in my repo, read it, and told me which part breaks on Windows.
this is the whole test: what i asked, both pull requests, the checks, and what i'd have to fix. both pull requests are public, so you can check every word.
what's inside:
the goal, word for word
the setup, and the one thing i got wrong
Claude's run
Viktor's run
what i had to fix
the two pull requests, side by side
why the difference
what it means if you don't code
how to run this test yourself
1. the goal

the repo is my copy of an open source Next.js template for cloning websites with coding agents. you give an agent a URL, it rebuilds the site as a Next.js app.
the problem is a real open issue on the original template: every clone gets built into the root app, mixed with the template itself. after one site, the template isn't a template anymore. so i can't start the next site without cleaning up first.
i wrote it as a goal, not a task. it doesn't say how. it says what done looks like:
Goal for my repo Ngln01ennn/ai-website-cloner:

I want to reuse this template for many sites. Right now every clone
gets built into the root app and mixed with the scaffold, so I can't
start the next site without cleaning up first.

Make each cloned site live in its own folder as its own app, keep the
root app clean, and update the clone-website skill and the docs so the
agent uses the new flow by default.

Done means: npm run check passes at the root with a clone folder
present, and inside the new clone folder. I work on Windows, so it has
to work there too. Open a pull request when it's ready.
remember the last two lines. "I work on Windows" is where this test was decided.
2. the setup, and the one thing i got wrong

same repo, same starting commit
same message, pasted, not retyped
Claude: the agent in my desktop app, the one i already use every day
Viktor: the Viktor web app, with GitHub connected to this one repo only
each one opens its own pull request. nothing gets merged until i've read it
the thing i got wrong: i ran them one after the other, Claude first. so when Viktor started, pull request #2 was already sitting in the repo. Viktor could see it.
keep that in mind for everything below. next time i start both at the same minute.
3. Claude's run

Claude came back with pull request #2:
a new command, npm run new-clone, that creates clones/ with a folder per site, each one its own Next.js app
the root app ignores that folder: lint, typecheck, Tailwind and Docker
the clone-website skill and the docs point to the new flow
a new CI step that creates a clone, checks the root with it present, then checks the clone itself
11 files changed, 181 lines added. about 9 minutes from start to pull request. CI green on the first run.
solid work. small, readable, and honest: its own description says "Not tested on a real Windows machine."
CI ran on Linux only. for a goal that ends with "I work on Windows", that's the gap.
4. Viktor's run

20:59, i sent the goal. within a minute Viktor replied with a plan in plain words, including "the scripts will work on Windows."
21:00, one minute later, he came back with this:
he found pull request #2, read it, and flagged a problem. i checked, and he was right: on a Windows checkout, line endings turn into CRLF, and one of the text edits in #2 only matches LF. so on Windows, an extra CSS line is left in every clone. it doesn't break the check, so CI would never have caught it.
then he asked me: build a separate pull request, or add the fixes to the existing one? his pick was separate, "since you can compare the two." i said separate.
21:06, pull request #3 was up. here's what's in it:
a new command, npm run new-site, that creates sites/ with a folder per site, each one its own Next.js app
the root app ignores sites/, the same idea as #2
10 tests for the generator, added to npm run check
CI on two machines, Linux and Windows. on Windows it runs in PowerShell, the way i would
a CRLF test: the generator runs against a copy of the template with Windows line endings
it refuses folder names Windows can't handle, like con and nul
a check that each site's build stays inside its own folder
17 files changed, 643 lines added
21:10, the hand-off. he didn't just drop a link. he checked CI himself, listed the one decision he made for me, and listed what he hadn't tested yet:
what he checked: CI on Linux and Windows, root and site checks
the choice he flagged: site folders get committed, not gitignored. "Tell me if you want them gitignored instead."
what he didn't test: a full clone run, Docker builds, a real Windows machine
what he offered next: a real clone of a test site with the new flow
that list of what he didn't test is the part i trust most.
5. what i had to fix

Claude's pull request #2:
the CRLF line. on Windows, the root-only CSS line stays in every clone. harmless, but wrong. Viktor found it, not me
no Windows proof. one Linux job
Viktor's pull request #3:
nothing failed. both CI jobs green on the first push, and his 10 tests pass when i run them too
one decision left for me: commit the site folders or gitignore them. he asked instead of guessing
it's a bigger review. 643 lines against 181
i haven't merged either one yet. Viktor merges only what i allow, and the merge button stays mine
6. the two pull requests, side by side
pull request: #2 from Claude · #3 from Viktor
started: 20:46 · 20:59
pull request open: 20:55 · 21:06
files changed: 11 · 17
tests added: 0 · 10
CI: Linux · Linux and Windows
the Windows line endings bug: had it · caught it
asked me before a decision: no · twice
both under 10 minutes. so speed wasn't the difference.
both pull requests are public, so check them yourself:
github.com/Ngln01ennn/ai-website-cloner/pull/2
github.com/Ngln01ennn/ai-website-cloner/pull/3
7. why the difference
Claude read "I work on Windows" as a note. Viktor read it as part of done.
his own pull request says it in one line: "Windows support is proven by the job, not assumed."
and he stayed on the work after the pull request. he checked his own CI, told me what was still untested, and offered the next step. all of it ran on his own computer in the cloud, a Linux worker with Node 24 according to his pull request, not on mine.
that's the gap i saw: not who writes code faster, but who treats "done means" as the job.
8. what it means if you don't code
look at the message in section 1 again. there's no code in it.
a problem. an outcome. a "done means" line.
anyone on my team who knows what done looks like could have sent it. Viktor turned it into a pull request with tests and two green CI jobs, and the decision that mattered came back to a human.
that's the part i'd copy. with Viktor, everyone on the team ships.
9. how to run this test yourself
1. pick one real goal from your backlog. one with a "done means" line. if you can't write that line, it's not ready.
2. same repo, same starting commit. your coding tool and your AI employee each open their own pull request.
3. send the same words to both. paste, don't retype.
4. start them at the same time. i learned this one the hard way.
5. compare the pull requests, not the chat. files, tests, checks, and what's listed as not tested.
6. merge only what you've read. Viktor waits for your yes on that.
i gave Viktor a goal and came back to a pull request that proved the part i cared about most: it works where i work.
if your backlog has a goal like this one: hire @viktor_com and give him the first one. start free.
#AIemployee #everyoneships #buildinpublic
Paid Partnership

---

## 6. @ClaudeCode_love（2026-12-01 12:35:02）

**URL:** https://x.com/ClaudeCode_love/status/2127743271938211987

【衝撃】
海外の開発者が40日分のClaude Codeのログを調べたら、Opus 5.5の使用量の11.2%が「待っているだけ」で消えていた

これ、何がヤバいかというと
・Opus 5.5が動いた42,625回のうち、ファイルを書き換えたのは3.7%だけ
・3,296回は、処理が終わったかをsleepやtailで見に行っただけ。API換算で2,828ドル分
・夜通し動かした1つのセッションでは1,104回見に行き、朝のClaudeの報告は「まだ最適化を1つも試せていない」
・公式ドキュメントによると、Claude Codeはツールを使うたびに会話全体を送り直す。見に行くだけでも使用量は増えていく

つまり
 sleepで待って、何度も見に行かせる
 裏で動かして、変化があった時だけ知らせてもらう

CLAUDE.mdに貼るなら、この3行
- 長くかかるコマンドは run_in_background で動かす
- ログやCIの見張りは Monitor を使い、変化があった時だけ反応する
- sleep をはさんで何度も確認しに行かない

→ この数字は、GPUを遠隔で動かす開発者1人のログをGemini 4 Neonで集計したもの。割合は人によって変わる。
→ それでも「待たせ方」は、今日1分で直せる。自分の使用量の内訳は /usage で見られる。

待たせ方を直したら、次に使用量を減らせるのはモデルの使い分け。
トークン消費を67%減らした「エスカレート式」の運用術は、この記事に書いてあります

--- 引用ツイート (https://x.com/ClaudeCode_love/status/2051287112864223572) ---
トークン消費67%カットを実現する：ClaudeCode「エスカレート式」運用術
10
151
1,250
213万
「うああ今日もClaude Codeの使用制限きた😭ケチ！💢」気持ちはわかります。でも、それあなたの運用方法が悪いのかも？→じゃあどうすれば？→この記事を見る→トークンの節約法を理解→誰でも解決！！！！
ではいきましょう！！！
皆さんClaude Codeを使っていて、こんな経験ありませんか？
・プロンプトの途中で突然「使用制限に達しました」と表示される
・$200/月のプランなのに数時間ごとにレート制限に引っかかる
・制限を気にしながら使うせいで、集中力が途切れて生産性が落ちる
・制限回避のためにプランをアップグレードすべきか毎月悩んでいる
・重要な作業の途中で止まるから、結局別のAIに逃げてしまう
海外で67万フォロワーを持つAI活用のトップインフルエンサー Miles Deutscher（@milesdeutscher）が書いた記事が335万いいねの大バズ中😳
彼自身も$200/月のAnthropicプランを使いながら、日常的にレート制限に引っかかっていたそう。しかし「Claudeの仕組みを根本から理解し直した」ことで、過去3週間は一度もトークン制限に到達していないとのこと。
今回はその内容をわかりやすく噛み砕いて解説します👇
元ポストはこちら：https://x.com/milesdeutscher/status/2049618781841031551
■ 𝗦𝘁𝗲𝗽 𝟭：𝗣𝗹𝗮𝗻𝗻𝗶𝗻𝗴（計画と実行を完全に分離する）
Milesが最初に指摘するのは「Claude Opusでブレストするな」という点。
これ、やっている人かなり多いはず。アイデアが浮かんだらとりあえずOpusに投げて壁打ちする。気づいたら30分経っていて、制限に到達。心当たりありませんか？
Milesが深掘りして発見した事実はこうです。
「テキストチャット自体はトークンをそこまで消費しない。本当に消費するのは、コーディング・ビルド・デザインなどの実行系タスク」
つまり、何を作るかを考えるフェーズ（計画）と、実際に作るフェーズ（実行）を明確に分けるだけで、高コストモデルの消費量が激減する。
Milesは具体的な比較を出しています。同じファイナンス追跡アプリを作る2人の場合：
Person A：計画に2分しか使わず、設計が甘いままビルド開始。結果、3回作り直し
Person B：計画に20分かけて設計を固め、ビルドは1回で完了
Person Bはこのタスク単体で約67%のトークンを節約。金額にして$1.50の差。これが1日に何タスクもあると考えると、月単位では数十ドルの差になる。
Claude Codeを使っている人なら、Shift+Tab×2で入れる「Plan Mode」がまさにこの思想を体現した機能です。
Plan Modeに入ると、Claudeはコードを書かずに設計・計画に集中する。つまり実行トークンを消費せずに、アーキテクチャや方針を固められる。
さらに、計画フェーズ自体も安いモデルに任せるのがMiles流。Opusで壁打ちする代わりに、Haikuで十分。Haikuはブレスト用途なら十分賢く、コストは桁違いに安い。
実践ポイント：
・アイデア出し・壁打ち・設計はHaikuで行う
・設計が固まり「あとは作るだけ」になってからOpusに切り替える
・Claude CodeならPlan Mode（Shift+Tab×2）を毎回使う癖をつける
・「考える時間」をケチるほど、「作り直す回数」が増えてトータルで損する
■ 𝗦𝘁𝗲𝗽 𝟮：𝗖𝗵𝗮𝘁 𝗟𝗲𝗻𝗴𝘁𝗵（チャットの長さが全てを支配する）
長いチャットはサイレントキラーだとMilesは言います。これは多くの人が見落としている最大の落とし穴。
仕組みはこうです。Claudeは毎回メッセージを送るたびに、そのチャット内の全コンテキストを読み直している。つまり：
・チャットが10メッセージの時：10メッセージ分のトークンを読む
・チャットが100メッセージの時：100メッセージ分のトークンを読む
チャットが長くなるほど、1メッセージあたりのコストが雪だるま式に増えていく。しかも問題はコストだけじゃない。古い情報が混ざることで、Claudeの出力品質自体が劣化する。関係ない過去の文脈に引っ張られて、的外れな回答が増える。
Milesの解決策は2つ。
𝟭. 𝗣𝗿𝗼𝗷𝗲𝗰𝘁𝘀を活用する
繰り返し同じ種類のタスクをやるなら、1つの長大なチャットではなく、Projectの中に複数のサブチャットを作る。
Miles自身はX執筆用のProjectを持っていて、新しい記事を書くたびに新規チャットを開いている。Projectの設定（Instructions）は全チャットで共有されるから、毎回「自分はこういう人で、こういうスタイルで書いて」と説明し直す必要がない。
さらに賢いのが、Project Instructionsにこの1文を入れておくこと：
「Be cognisant of the fact I'm trying to save account usage. Be concise in your answers, and when appropriate, advise me on when I should start a new chat or any other tips that may help me reduce token usage.」
これだけで、Claude自身がトークン節約のアドバイザーになってくれる。「そろそろ新しいチャットに移った方がいいですよ」と教えてくれるようになる。
𝟮. メガプロンプトで文脈を圧縮引き継ぎ
どうしても今のチャットの文脈を次に持っていきたい場合。チャットの最後にこう言う：
「I'm moving to a new chat; give me a prompt I can use to restart this session without losing any of our context from this conversation.」
Claudeが全文脈を圧縮した1つのプロンプトを生成してくれる。これを新規チャットの最初に貼るだけで、文脈ロスなく軽量なチャットで再スタートできる。
覚えておくべき鉄則：
「1つの超長チャット」より「3つの短いチャット」の方がトークン効率は圧倒的に良い。迷ったら新しいチャットを開く。これだけで制限に到達する頻度が激減する。
■ 𝗦𝘁𝗲𝗽 𝟯：𝗣𝗿𝗼𝗽𝗲𝗿 𝗠𝗲𝗺𝗼𝗿𝘆（Claudeの記憶を外部ファイルで永続化する）
Claudeの最大の弱点の1つ。それは文脈を忘れることです。
デフォルトのClaudeは、あなたの好みや過去の指示をほとんど覚えていない。結果として何が起きるか：
・毎回同じ前提条件を説明する → その分トークンを消費
・過去に修正したミスを繰り返す → 再度修正のやり取りでトークンを消費
・好みを忘れて不要な出力をする → リテイクでトークンを消費
この悪循環を根本から断ち切る方法をMilesは紹介しています。
やり方はシンプル。PCのデスクトップにフォルダを1つ作り、中に2つのMarkdownファイルを置く。
𝗜𝗻𝘀𝘁𝗿𝘂𝗰𝘁𝗶𝗼𝗻𝘀.𝗠𝗗（指示書）
Claudeへの恒久的なルールと指示を書くファイル。
構成例：
・## Who you are → 自分の役割・専門性
・## What you do → Claudeに期待する振る舞い
・## Rules → 絶対に守らせたいルール
そして最も重要な1行をここに入れる：
「Update Memory.MD with my preferences over time.」
この指示があることで、Claudeが会話の中で学んだあなたの好みや修正を、自動的に2つ目のファイルに書き込んでくれる。
𝗠𝗲𝗺𝗼𝗿𝘆.𝗠𝗗（記憶ファイル）
Claudeの「第二の脳」として機能するファイル。使えば使うほど賢くなっていく。
構成例：
・## Preferences → 好みのスタイル、フォーマット
・## Corrections → 過去に修正された事項
・## Patterns → 繰り返し使うパターン
具体例：あなたが「emダッシュを使わないで」と一度言えば、Claudeがこのファイルに記録する。次回以降、何も言わなくてもemダッシュは出てこなくなる。「見出しは##じゃなくて■を使って」と言えば、それも記録される。
このフォルダをClaude Code/Coworkにアタッチするだけで設定完了。フォルダの中身はClaudeが毎回読み込むので、チャットをまたいでも文脈が保持される。
一度使い始めたら、もう元には戻れないとMilesは言っています。再説明にかかっていたトークンがゼロになるのは、体感としてかなり大きい。
■ 𝗦𝘁𝗲𝗽 𝟰：𝗠𝗼𝗱𝗲𝗹 𝗦𝘁𝗮𝗰𝗸𝗶𝗻𝗴 & 𝗦𝗲𝗹𝗲𝗰𝘁𝗶𝗼𝗻（モデルの使い分けで90%を節約）
「Opus 4.7を全てに使うのは完全な無駄遣い」とMilesは断言しています。
多くの人がやりがちなのは、「一番賢いモデルを常に使えば間違いない」という思考。でもこれは「近所のコンビニに行くのにフェラーリを出す」ようなもの。
Milesが実践しているのは「エスカレート方式」。
Haiku（軽いタスク）→ Sonnet（中程度のタスク）→ Opus（重いタスク・最終仕上げ）
この順番で始めて、本当に能力が足りない時だけ上のモデルに切り替える。実感として、90%のタスクはOpus以外で十分に処理でき、Opusが本当に必要なのは残り10%だけだとのこと。
さらに細かいチューニング：
・𝗘𝘅𝘁𝗲𝗻𝗱𝗲𝗱 𝗧𝗵𝗶𝗻𝗸𝗶𝗻𝗴：普段はオフにしておく。複雑な推論や数学的タスクの時だけオン。オンにするとトークン消費が跳ね上がるので、本当に必要な場面だけ
・𝗦𝘁𝘆𝗹𝗲𝘀（スタイル設定）：Claudeのホーム画面から「Concise」スタイルに切り替えられる。これだけで回答が短く簡潔になり、出力トークンが大幅に減る。多くの人がこの機能の存在すら知らない
・𝗟𝗼𝘄 𝗘𝗳𝗳𝗼𝗿𝘁：Claude Codeでは「Low」エフォートモードを選択可能。簡単なタスクならこれで十分で、処理速度も上がる
そしてClaude以外の選択肢も忘れないこと。ニュース検索、リサーチ、要約のような単純タスクには、KimiやDeepSeekなどの無料・安価なオープンソースモデルで十分対応できる。Claudeの枠は「Claudeでしかできないこと」に温存する。
■ 𝗦𝘁𝗲𝗽 𝟱：𝗧𝗼𝗼𝗹 𝗦𝗽𝗹𝗶𝘁𝘁𝗶𝗻𝗴（ツールごとの使用枠を戦略的に使い分ける）
ほとんどの人が気づいていない事実。Claudeの各ツールには、それぞれ独立した使用パラメータが存在します。
具体的には：
・Claude Code / Claude Chat → 同じプランの使用枠を共有
・Claude Design → 完全に別枠
この仕組みを知らないと何が起きるか。例えば、Claude Codeの中でUIデザインのモックアップを作らせる。これはCode/Chatの枠を消費する。でもClaude Designという別ツールには未使用の枠が丸々残っている。同じデザインタスクをClaude Designでやれば、Code/Chatの枠を一切消費せずに済む。
各ツールは、それぞれ設計された本来の用途に使うのが最もコスパが良い。
Milesのルール：
・コーディング → Claude Code
・デザイン → Claude Design
・対話・分析 → Claude Chat
・それぞれのツールが得意なことに使い、苦手なことを無理にやらせない
■ 𝗕𝗼𝗻𝘂𝘀 𝗧𝗶𝗽𝘀（すぐ使える追加テクニック集）
・追加クレジット購入：$20→$100のようなプランアップグレードを検討する前に、数ドルだけクレジットを追加購入する選択肢がある。月末にちょっと足りない時はこれで十分
・Claude Skills：繰り返しタスクを自動化するスキルを構築しておく。毎回同じ手順を説明する代わりに、スキルとして保存すれば1コマンドで実行できる
・使用量トラッキング：定期的に使用状況を確認する習慣をつける。Claude Codeなら /Usage コマンドで即座に確認可能。「あと何%使えるか」を把握していれば、使い方を調整できる
・Overviewセクション：最近追加された新機能で、使用状況の概要が一目でわかるダッシュボードが見られる
・制限に近づいたら行動を変える：残り20%を切ったら、Haikuに切り替える、Extended Thinkingをオフにする、チャットを短く保つ、など意識的にモードを切り替える
■ まとめ：この方法で3週間、制限ゼロを達成
Milesがこの5ステップを実践してから3週間、一度もトークン制限に引っかかっていないとのこと。$200/月のプランを変えずに、です。
ポイントを整理すると：
・Step 1：計画はHaikuで、実行はOpusで。フェーズを分離するだけで67%削減
・Step 2：チャットは短く保ち、Projectsで管理。3つの短いチャット ＞ 1つの長いチャット
・Step 3：Memory.MDで記憶を外部化し、再説明コストをゼロにする
・Step 4：エスカレート方式で90%をOpus以外に回す。Styles・Effort設定も活用
・Step 5：ツールごとの使用枠の違いを把握し、適材適所で使い分ける
AIの利用コストが今後安くなる見込みは正直薄い。むしろモデルが高性能化するほど、トークン単価は上がる傾向にある。だからこそ、今のうちに「正しい使い方」を身につけておくことが、長期的な節約に直結します。
Milesも言っている通り、問題は「プランが安いこと」ではなく「使い方が間違っていること」。正しく使えば、今のプランのままで制限に引っかからない生活は十分に実現可能です。
この記事が少しでも参考になった方へ。
𝗖𝗹𝗮𝘂𝗱𝗲 𝗖𝗼𝗱𝗲 𝗦𝘁𝘂𝗱𝗶𝗼 @ 𝗝𝗮𝗽𝗮𝗻（@ClaudeCode_love）は、
Claude Codeガチ勢3人で運営しているアカウントです。
実務レベルのCLI活用・自動化を毎日発信しています。
現在は上場企業とAIエージェントを共同開発中。
普段の発信内容👇
・Claude CodeやClaudeを活用したリアルなプロダクト開発事例
・Claude Code活用／Vibe Coding／開発トレンドの整理
・海外のClaude Codeに関する最新情報
開発思想から設計、実装、改善まで、
「作って終わり」ではなく動くプロダクトを世に出すところまでを
海外の情報や１次情報をまとめています。
ご関心のある方は、ぜひフォローしてチェックしてみてください👀有益だと思います！

---

## 7. @yurshevv（2026-11-30 22:12:54）

**URL:** https://x.com/yurshevv/status/2127526308335042683

this is f*cking gold. Anthropic pays its engineers 6 figures to build these Claude configs. then the company dumped the whole stack on github for free. 201K stars. and you are still typing "write me a cover letter" into Fable 5.2

Dario Amodei himself said AI will wipe out half of entry-level white-collar jobs in 5 years. the exact tools he was talking about are these 9 repos. OpenAI, Microsoft, NVIDIA, Vercel, Hugging Face, Cloudflare and AWS joined in. 1,200+ skills. 300K stars combined:

1. Skills by Anthropic. 201K stars
how Claude makes Word, PDF, PowerPoint and Excel files from one prompt

http://
github.com/anthropics/ski
lls
…

2. Knowledge Work Plugins. 37K stars
ready plugins by Anthropic that turn Claude into a sales, legal or finance specialist

http://
github.com/anthropics/kno
wledge-work-plugins
…

3. Agent Skills by Vercel. 35K stars
your agent writes faster React and reviews web design like a senior engineer

http://
github.com/vercel-labs/ag
ent-skills
…

4. Skills by Hugging Face. 11K stars
train and ship AI models straight from your agent. no notebooks

http://
github.com/huggingface/sk
ills
…

5. Plugins by OpenAI. 8K stars
62 ready Codex plugins. Figma, Notion, the stack you already use

http://
github.com/openai/plugins

6. Skills by NVIDIA. 4K stars
500+ skills pulled straight from NVIDIA's own product repos

http://
github.com/NVIDIA/skills

7. Skills by Cloudflare. 3K stars
your agent builds and ships on Workers without you opening the docs

http://
github.com/cloudflare/ski
lls
…

8. Skills by Microsoft. 3K stars
175 skills and AGENTS.md templates for building on Azure

http://
github.com/microsoft/skil
ls
…

9. CLI Agent Orchestrator. 1.7K stars
by AWS. one boss agent runs Claude Code, Codex and Kiro at once

http://
github.com/awslabs/cli-ag
ent-orchestrator
…

99% will keep buying AI courses while entry-level jobs disappear. 1% will fork these tonight and ship next week

which one are you cloning first?

--- 引用ツイート (https://x.com/yurshevv/status/2115880049379364982) ---
10 Claude Code plugins I’d install on day one
30
154
1,227
180万
i spent one evening going through Anthropic's own plugin directory and realized i had been using Claude Code like a complete tourist for the last 6 months
528 plugins. the top 7 of them have almost 4 million installs between them. Frontend Design alone passed 1.1 million. Superpowers passed 1 million. and most people i talk to on X have installed exactly zero of them
the brutal part: every single one is free. every single one fixes the exact thing people keep complaining about Claude Code in replies. and nobody is talking about them because the directory is one click deeper than the chat window
the timing matters more than the numbers. on october 22 Anthropic quietly handed Agent Skills to the Agentic AI Foundation, the same home as MCP. 70+ platforms integrated the standard inside a week. ChatGPT. Cursor. GitHub Copilot. VS Code. a skill you install today is not a Claude toy anymore. it is a f*cking standard
Boris Cherny, who built Claude Code, said it in one line that keeps resurfacing on X: "Agent Skills started as an experiment in Claude Code." the experiment is now the plumbing of the entire agentic internet, and the top 10 folders are open on github right now
here are the 10 i would install in this exact order. ranked by what they fix, not by what they do
1. Frontend Design — 1,134,112 installs
the cure for AI slop. before Claude writes a single line, it picks a real aesthetic (brutalist, editorial, retro, minimal) and builds to it. no more purple gradient and the same default font on every landing page you ship. the most installed plugin in the whole directory. install this first and the quality of everything else jumps overnight
→ github.com/anthropics/skills/tree/main/skills/frontend-design
2. Superpowers — 1,009,371 installs, 308k github stars
Jesse Vincent's full method for agentic coding. brainstorm, plan, write tests first, build, review, then debug from the root cause instead of guessing. this is the one that stops Claude from "vibing" at 2am and starts shipping code that actually passes CI
→ github.com/obra/superpowers
3. Code Review — 438,525 installs
Anthropic's own. several specialized agents review your pull request and score how confident they are about each issue. Boris Cherny himself said this plugin runs on all of his PRs and "catches almost every bug." if the guy who built the thing uses it, that is the only endorsement you need
→ github.com/anthropics/claude-plugins-official

4. Context7 — 417,801 installs
half the bugs AI writes come from outdated documentation. Context7 pulls the CURRENT docs for every library you actually use, so Claude stops inventing APIs that died two versions ago. 80% of the "why is this breaking" moments disappear the day you install it
→ github.com/upstash/context7
5. Code Simplifier — 346,763 installs
after Claude builds something, this agent walks back through it and cleans it up for clarity and consistency without changing behaviour. the difference between "it works" and "i can read this in a month." install it and your git diffs stop looking like someone's first week on the job
→ github.com/anthropics/claude-plugins-official
6. Playwright — 319,887 installs
gives Claude a real browser. not a screenshot. not a dom dump. a real browser. it opens your app, clicks the buttons, fills the forms, checks the thing it just built actually works end to end. built by Microsoft, free forever
→ github.com/microsoft/playwright-mcp
7. GitHub — 319,381 installs
the official GitHub server. Claude opens issues, manages pull requests, searches repos, without you copy-pasting a single URL. once this is wired in you stop keeping the GitHub tab open at all
→ github.com/github/github-mcp-server
8. Claude-Mem — 104k github stars
every new session Claude forgets everything. you re-explain your project every morning like it is your first interview. Claude-Mem records what your agent did last session and loads that context back when you start the next one. this is the one that makes the system feel human
→ github.com/thedotmack/claude-mem
9. Obsidian Skills — 50k github stars
made by kepano, the CEO of Obsidian himself. teaches your agent how to actually work with your vault. notes, links, canvases, backlinks. the cleanest Claude second brain on the market, and you do not pay for a single paid plugin to run it
→ github.com/kepano/obsidian-skills
10. Skill Creator
a skill that writes skills. you describe how you want something done, and Claude builds a proper skill for it with instructions, tests, and evals. every workflow you repeat becomes one command. this is where the system starts compounding on itself
→ github.com/anthropics/skills/tree/main/skills/skill-creator
read this before you install anything
october 2026 earned its own name: "Black October." AI tools surfaced critical PHP flaws that forced sites offline across the internet, and people kept asking me the obvious question: can a plugin ship malware? yes it can. skills run scripts on your machine. stick to verified plugins in Anthropic's directory. for anything else, open the SKILL.md and the scripts first and read them. two minutes of reading beats one bad night
where to start
if you install nothing else, install these three on day one:
> Frontend Design (so Claude stops writing slop)
> Superpowers (so Claude stops guessing)
> Claude-Mem (so Claude stops forgetting)
those three change how Claude Code feels within the first hour
all 10 are free. no subscription. no course. no paid plugin masquerading as a solution to a problem Anthropic already shipped a fix for
the question that is going to start fights in the replies: how many of these 10 do you have installed right now, and if the answer is less than 3, what the f*ck are you waiting for
bookmark this before the next guide you read links a repo that got archived. i test a new Claude Code setup every week and i post what breaks and what sticks

---

## 8. @Shuhei_Ohno（2026-12-01 03:45:51）

**URL:** https://x.com/Shuhei_Ohno/status/2127610100114407663

Claudeの新しい「プロジェクト」を設定しました。

これまで「プロジェクト」はClaudeのチャットの機能で、資料と会話をまとめておく「フォルダ」のようなものでした。

9月にClaude Codeで、会話型に作り直された新しいプロジェクトのベータ版が始まっていて、ついにTeamプランにも提供されました！
ChatタブとCodeタブのどちらからでも開けます。

新しいプロジェクトは、単なるフォルダではなく、Claudeに次々と仕事を頼める「窓口」のようなチャットです。

やりたいことを伝えると、Claudeがコーディネーターとしてタスクごとにスレッドを立て、それらを並行で進めて報告してくれます。

そして、各スレッドでは、クラウド上のClaude Codeが1つずつタスクを進めていくイメージです。
さらに、プロジェクトの指示とメモリを全スレッドで共有し、PCを閉じても作業が続き、必要ならPC上のフォルダでも作業するようです。

税理士業務であれば、論点別の分析や、顧問先ごとの作業を並行で回すとか、いろいろ活用できそうですよね。

今回は「税制改正ウォッチ」で試してみました。

もう少し研究が必要ですが、新しいプロジェクト機能もAI研究会で近々ご紹介できればと思っています。

--- 引用ツイート (https://x.com/claudeai/status/2127510153205608636) ---
Projects are now in beta on Team and Enterprise plans.

Give Claude a large job, like answering an RFP or a code migration, and it splits the work into threads and runs them in parallel.

---

## 9. @ClaudeCode_UT（2026-11-30 22:45:03）

**URL:** https://x.com/ClaudeCode_UT/status/2127534402506981471

これが欲しかった
Claude Codeで管理画面やLPを作るときに
「数字をいい感じに見せて」で
うまくいかないならグラフの動きの名前で頼むのがコツ。

・売上の数字がただ並んでいるだけ → 「売上はKPIカードで数字を数え上げて前月比を後から出して」
・目標を超えたのか一目で分からない → 「目標ラインを点線で引いて超えた棒だけ色を変えて」
・線が多すぎて何を見ればいいか分からない → 「伝えたい1本だけ色を付けて他の線は薄くして」

AIにそのまま送れる
「数字とグラフが伝わる動き16選」を
見本付きで1本の動画にまとめました。

保存推奨

--- 引用ツイート (https://x.com/ClaudeCode_UT) ---
これClaudeに読み込ませたら広告作る時に大変なリサーチが10倍早く高品質になった

---
