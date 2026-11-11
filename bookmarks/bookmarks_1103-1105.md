# Xブックマーク 2026-11-03 〜 2026-11-05

- **対象期間:** 2026-11-03 〜 2026-11-05
- **総件数:** 3件

---

## 1. @aiedge_（2026-11-05 18:32:00）

**URL:** https://x.com/aiedge_/status/2118411021903876462

Claude 2.0が登場し、それは完全なゲームチェンジャーです。

見逃していたなら、この記事全体をOpus 5.5に投入するだけです。

Anthropicからの大規模なアップグレード。

--- 引用ツイート (https://x.com/aiedge_/status/2118005624479052232) ---
Claude 2.0: Everything That's Changed (FULL GUIDE)
12
41
367
36万
Claude 2.0 is here, and it's incredible.
Claude has changed more in the last few weeks than most people realize.
Here's everything worth knowing (including prompts to test yourself). 
I. Giving Claude a Team of "Helpers"
You can now equip Claude with a team of "helper" subagents that pop up in sidechats. 
Instead of researching, writing, and planning in separate chats, you give Claude the main job and let its helpers work on different parts in parallel. The main conversation collects their work when they're done.
Let's say you're launching a $49 digital product. You need competitor research, X posts, and a sales page. Rather than prompting for all three one after another, try this:
example
Prompt:
I'm launching a $49 [product] for [target audience]. Start three helpers in parallel.

Research five competitors, including their offers, pricing, and positioning.

Draft five X posts for the launch using my product description and writing style.

Draft a simple sales page covering the problem, offer, benefits, and FAQs.

Give every helper the same product and audience context. When they're done, combine the results, flag anything that conflicts, and tell me what still needs my decision. Don't publish anything.
You can follow each helper's progress from the task panel where the feature is available.
For a larger ongoing project, Claude Code can also work with an approved repository of source files. That prevents every helper from working with a different version of the facts.
II.  Manage Your Other Sessions in One Chat
Claude Code can now work across supported desktop sessions. One session can check what others are doing, ask for updates, and pass along changes without you having to reopen everything.
For example, if you're working on several articles, builds, or research tasks, create one manager session using this prompt:
Act as my project manager. Review the Claude Code sessions you can access.

Give me three lists: Needs my decision, Finished, and Stuck. 

Keep each item to one line, with the session name and next action.

Suggest a clean way to group and rename the sessions. Ask before changing or archiving anything.
You can also give it a correction that applies elsewhere:
Our product is for beginners, not experienced users. Tell the launch-post and sales-page sessions to revise their drafts for beginners. Show me what changed.
This is a more practical way to supervise several tasks at once:
III. Use Side Chats + Split Screen
You can now open a Side Chat by clicking the tab menu at the top-left corner of Claude Code and selecting Side Chat. Alternatively, type /btw in your chat.
The side chat already has your main conversation's context, so you can ask questions, check an assumption, or clarify something without interrupting the original task.
Another useful addition is Split Screen.
You can now have multiple Claude Code sessions open side by side instead of constantly switching between chats.
To use it, simply right-click another chat in your sidebar, select: 
Open in → Split view. 
Alternatively, hold Option on Mac or Alt on Windows while clicking a chat.
For example, you could have one session researching competitors, another writing content, and a third working on a website, all visible at once.
You can also pop supported panels into separate windows and move them across monitors.
This makes it much easier to oversee multiple agents, review their progress, and manage different projects without losing track of what's happening.
IV. Edit Docs and Google Sheets Directly in Claude
Claude Docs are new. 
You can review the draft, make changes together, and share or export the finished document. Claude Design and Slides are also now closer to the same workflow.
Claude can also update an actual spreadsheet while keeping the rest of your research in context.
Example prompt:
Open my connected Google Sheet at [link]. Use the competitor research in this project to fill in these columns: Company, Product, Price, Target Audience, Main Offer, and Source.

Add one row per competitor. Leave anything unverified blank and don't overwrite existing data. Tell me what you added once finished.
No repeated copying and reformatting. 

Connect the relevant Google app and review the changes before using the sheet for important decisions.
V. Clean Up the Skills Eating Your Context
The more Skills and plugins you add, the more instructions Claude may need to carry into its sessions. Some of them could be taking up context even if you barely use them.
In Claude Code, there's a new command, /skill-doctor to see which installed Skills are costing the most context and which ones you haven't been using.
Then ask:
Based on this report, which unused Skills should I disable first? Rank them by context cost, explain each in one line, and don't change anything yet.
It will show you which instructions are taking up space unnecessarily.
VI. Customize Claude With "Mods"
Claude Code now supports Mods, which let you change parts of how the app works instead of waiting for an official setting.
For example, you could build a Mod that shows a desktop notification when a long task finishes, with a one-line summary of the result.
Try this in Claude Code:
Build a simple Mod that notifies me whenever a task finishes after running for more than one minute. 

Include a one-line summary and a way to jump back to the session. Show me the code and ask before installing it.
Mods are built with TypeScript and can be packaged inside plugins. Only run ones you trust: they can have the same computer access as Claude Code itself.
VII. Other Features Worth Trying (older features that got mini upgrades)
A few smaller changes round out the new experience:
Dispatch: On accounts that already have access, you can assign work from your phone and return to the result on your desktop. For tasks using local files, your computer must stay awake with Claude Desktop running.
Claude Design: Create and refine one-pagers, prototypes, and other visual work in the same conversation. You can give it a design system so the output follows your existing brand.
Plugins and Skills: Browse the available library before building everything yourself. You may already find a useful workflow for writing, marketing, research, or finance.
Final Thoughts
Thank you for making it this far.
For more AI content like this and practical guides, be sure to follow me here: @aiedge_. Every week, I break down the latest AI tools and workflows.
And if you want more guides like this straight to your inbox, join the AI Edge newsletter. Each issue covers the tools, prompts, and workflows that are actually worth your time.
👉 https://newsletter.aiedgehq.co/


記事の公開をご希望の場合
Plusにアップグレード

---

## 2. @dental_wani（2026-11-03 11:25:50）

**URL:** https://x.com/dental_wani/status/2117578997693632895

てぃ先生も言ってた方法なんだけど、
「ご飯中に立ち歩く」「仕上げ磨きで暴れる」
これ、叱る前の【ワンクッション】で劇的に変わります。

×「座って食べなさい！」

---

## 3. @claudecode84（2026-11-03 05:51:36）

**URL:** https://x.com/claudecode84/status/2117494886744404205

今夜、
これをClaude Opus 5.5に
貼り付けてください。

あなたの構築方法を
永遠に変えるに違いない

Claude Code内に
完全自律型のAIチーム構築します：

サブエージェント、独立したgit worktree、承認フック、
そしてレビューループ

このマスタープロンプトを
タイムラインを乗っ取る前に
保存してください 

--- 引用ツイート (https://x.com/claudecode84/status/2115647088134377843) ---
AIエージェントを逐一確認するのをやめて、最後のステップだけ承認する方法（完全講座）
12
127
36万
これ、Claude Codeを使っている人は絶対に知っておいた方がいい。
AIエージェントを毎回監視して、
作業のたびに承認しているなら、
そもそもシステムの設計が間違っているかもしれない。
多くの人は、AIエージェントを自動化するために、
より高性能なモデルを使おうとする。
Opusのような高性能モデルを使う。
プロンプトを改善する。
サブエージェントを増やす。
コンテキストを最適化する。
もちろん、どれも重要。
しかし、実はもっと根本的な問題がある。
それは、
AIエージェントが正しく仕事を進めるための
仕組みそのものが設計されていないこと。
たとえば、Claude Codeに複雑な仕事を任せるとする。
コードを分析して、問題を発見し、修正して、
テストして、成果物を完成させる。
一見すると自動化できているように見える。
しかし、実際には途中で何度も人間が確認している。
「この修正で大丈夫？」
「次に進んでいい？」
「テストが終わったけど、これで完成？」
これではAIが作業していても、人間は監督席から離れられない。
本当に必要なのは、AIの作業を毎回確認することではない。
AIが自分でミスを発見し、修正し、必要な仕事を適切な順番で進め、最後の重要な判断だけを人間に渡す仕組み。
その鍵になるのが、
「Loops（ループ）」と「Graphs（グラフ）」。
この2つの考え方を理解すると、AIエージェントの設計が大きく変わる。
仕組みを順番に解説します。

この記事を読んでくださってるあなたは、
きっとAIをもっと使いこなしたいと思っているはずです。
そんなあなたのために、
AIエージェントを自在に動かすための実践方法を完全解説。
AIを使うだけで終わらず、使いこなす側へ。
本気でAIを活用したい方はこちら👇
https://t.co/1y3Sog98pV
① Loops：AIエージェントに自己修正の仕組みを持たせる
まず理解するべきなのが「ループ」。
ループとは、AIエージェントが作業を実行し、その結果を検証して、失敗していれば修正する仕組み。
基本的な流れは4つ。
Produce → Check → Correct → Repeat
日本語にすると、
成果物を作る
結果を検証する
問題があれば修正する
合格するまで繰り返す
これだけを見ると、簡単に思えるかもしれない。
しかし、本当に重要なのは2番目の「Check」。
なぜなら、検証条件が曖昧だと、AIは間違った成果物を何度も修正し続ける可能性があるから。
たとえばClaude Codeに、
「コードを修正して、問題がないことを確認して」
と指示したとする。
Claude Codeが修正を終えて、
「問題なく修正できました」
と回答する。
しかし、それだけでは修正が正しい証拠にならない。
AI自身が「問題ない」と判断することと、プログラムが実際に正しく動作することは別だから。
そこで必要になるのが、客観的に判定できる合格条件。
例えば、
テストスイートがすべて成功している
指定されたファイル以外を変更していない
必要な機能が期待どおり動作している
すべての主張に検証可能な根拠がある
必須のチェックをすべて通過している
こうした条件なら、成功か失敗かを明確に判断できる。
反対に、次のような基準は危険。
「コードが良さそう」
「AIが自信を持っている」
「エラーが表示されなかった」
「レビュー担当のAIも問題ないと言っている」
これらは客観的な検証とは言えない。
特に注意したいのが、エラーが出ていないことは、正しさを証明しないという点。
例えば、認証処理に欠陥があっても、プログラム自体は正常終了する場合がある。
その状態で「エラーがないから成功」と判断すれば、問題を見逃してしまう。
だから、ループを作るときは作業内容より先に合格条件を決める。
「何を作るか」よりも先に、
「何を満たせば正しいと言えるのか」
を明確にする。
これがAIエージェントを自律的に動かすための第一歩。
② ループだけではAIエージェントは賢くならない
ここで多くの人が勘違いする。
ループを導入すれば、AIエージェントがどんな複雑な仕事でも効率的に処理できるようになると思ってしまう。
しかし、そうではない。
ループが改善できるのは、基本的に1つの作業単位の品質だけ。
どれだけ優秀なループを作っても、そもそも実行する仕事の順番が間違っていたら意味がない。
例えば、5つのタスクがあるとする。
A：コードの構造を調査する
B：外部ドキュメントを調べる
C：既存テストを分析する
D：修正案を作成する
E：成果物を検証する
これらをすべて順番に実行していたら、かなりの待機時間が発生する。
しかし、A・B・Cが独立しているなら、同時に実行できる。
それぞれの結果がそろった段階でDに進み、最後にEを実行すればいい。
つまり、問題は1つ1つの作業の精度ではなく、仕事全体の構造にある。
これを解決するのが次の仕組み。
③ Graphs：AIエージェントの仕事全体を設計する
グラフとは、複数の作業をどのようにつなぎ、どの順番で実行するかを定義する仕組み。
グラフには、主に2つの要素がある。
Node（ノード）
1つの独立した作業単位。
入力を受け取り、決められた仕事を実行し、結果を出力する。
Edge（エッジ）
ノード同士の依存関係。
ある作業の出力が、次の作業の入力として必要な場合に接続する。
ここで重要な考え方がある。
「次に実行する」という理由だけで、作業同士を接続してはいけない。
例えば、
「ファイルを要約して、そのあと天気を調べる」
という2つの仕事があるとする。
この場合、天気を調べるためにファイルの要約結果は必要ない。
つまり、2つの作業に依存関係はない。
順番に処理する必要がないため、並列実行できる。
AIエージェントのシステムでも同じことが起きている。
本当は同時に動かせる仕事を、単純なスクリプトで順番につないでしまっている。
これが無駄な待機時間の原因になる。
そこで、既存のワークフローにあるすべての接続について、次の質問をする。
「次のタスクは、本当に前のタスクの出力を必要としているか？」
もし答えがNOなら、その接続は不要かもしれない。
依存関係を整理するだけで、処理全体の速度が改善する可能性がある。
重要なのは、AIエージェントを何体動かすかではない。
必要な作業を、必要なタイミングで実行すること。
④ グラフを構成する4種類のノード
効率的なAIエージェントシステムを構築するとき、作業を4種類のノードに分けて考えると理解しやすい。
1. Splitter：仕事を分割する司令塔
Splitterは、大きな仕事を複数の小さなタスクに分割する役割。
この設計が間違っていると、後続のエージェントがどれだけ優秀でも効率が落ちる。
例えば、リポジトリ全体のセキュリティ監査を行う場合。
単純にフォルダ単位で仕事を分割すると、複数のエージェントが同じ処理を調査する可能性がある。
その結果、同じ問題を何度も報告したり、重要な問題を見落としたりする。
そこで、影響範囲や分析する観点に基づいて分割する。
例えば、
認証処理の監査。
外部APIとの通信の監査。
データベース操作の監査。
権限管理の監査。
こうすれば、各エージェントが異なる観点から分析できる。
大切なのは、ファイル数を均等に分けることではない。
重複を減らし、それぞれのエージェントが明確な役割を持つように分割すること。
2. Worker：独立して仕事を実行する担当者
Workerは、Splitterが作成したタスクを実行するAIエージェント。
ここで重要なのが、独立したコンテキストを持たせること。
例えば4体のAIエージェントに同じコードをレビューさせる場合。
すべてのエージェントが他のレビュー結果を見られる状態だと、最初のエージェントが発見した問題に、残りのエージェントの判断が引っ張られる可能性がある。
結果として、4体のエージェントを使っているのに、似たようなレビュー結果ばかり集まってしまう。
これでは4倍のコストを使って、ほぼ同じ意見を集めているようなもの。
だから、各Workerには明確な役割と独立した作業環境を与える。
それぞれが別々の観点から調査し、最後に結果を統合する。
これによって、レビューの多様性を確保しやすくなる。
3. Code Node：AIを使わずに処理する
これは意外と見落とされがちなポイント。
AIエージェントのシステムだからといって、すべての処理をAIモデルに任せる必要はない。
例えば、
JSONファイルを結合する
重複データを削除する
結果をスコア順に並べる
変更前後のデータを比較する
複数のレポートを集計する
こうした作業は、通常のプログラムで実行できる。
結果が明確に決まっている処理にまでAIモデルを利用すると、余計なトークンコストや処理時間が発生する。
さらに、毎回少しずつ違う結果が返るリスクもある。
だから、
判断や推論が必要な仕事はAIに任せる。
答えが一意に決まる処理はコードで実行する。
この使い分けが重要になる。
4. Gate：成果物を検証する関門
Gateは、各エージェントの成果物が合格条件を満たしているか判断する役割。
ここを通過できなければ、次の工程には進めない。
例えば、コード修正を担当したWorkerが成果物を提出したとする。
Gateは次の項目をチェックする。
テストに成功しているか。
変更範囲が適切か。
必要な機能が維持されているか。
定義された条件を満たしているか。
もし問題があれば、成果物を差し戻す。
問題がなければ、次のノードへ進める。
このGateが存在することで、人間がすべての中間成果物を確認する必要を減らせる。
ただし、Gateにも正確な検証条件が必要。
単に別のAIモデルに「これで大丈夫？」と聞くだけでは、十分な品質保証にならない。
⑤ ループはノードの内側、グラフはノードの外側
ここまでの仕組みを整理すると、非常に重要な構造が見えてくる。
ループは、1つのノードの内部で動く。
例えば、コード修正ノードなら、
コードを書く。
テストする。
失敗したら修正する。
再びテストする。
これを合格するまで繰り返す。
一方で、グラフは複数のノードの関係を管理する。
タスクを分割する。
並列で実行する。
結果を統合する。
Gateで検証する。
必要に応じて差し戻す。
ループは個々の仕事の品質を高める仕組み。
グラフは仕事全体の効率を高める仕組み。
どちらか一方だけでは不十分。
ループのないグラフは、未検証の成果物を大量生産する可能性がある。
グラフのないループは、間違った順番で仕事を進めていても気づけない。
この2つを組み合わせることで、初めて効率と品質の両方を追求できる。
⑥ 失敗したタスクだけを差し戻す
AIエージェントの自動化で、特に重要なのが差し戻しの設計。
例えば、4つのタスクを並列で処理したとする。
タスクA：成功。
タスクB：成功。
タスクC：失敗。
タスクD：成功。
このとき、全タスクを最初からやり直すのは大きな無駄。
A・B・Dは正しく完了している。
それなのに全体を再実行すると、すでに正しかった成果物まで書き換えられる可能性がある。
その結果、修正前には存在しなかった新しい問題が発生することもある。
だから、失敗したCだけを差し戻す。
そして、差し戻し時には明確な情報を渡す。
例えば、
UNIT：認証処理の修正
VERDICT：失敗
REASON：リダイレクトのテストに失敗
EVIDENCE：期待値302、実際の結果200
SCOPE：認証処理の対象ファイルだけ修正する
特に重要なのがSCOPE。
つまり、修正を許可する範囲。
これがないと、AIエージェントが関係のないコードまで修正してしまう可能性がある。
「ついでにこの問題も直しておきました」
という変更が積み重なると、最初の計画から大きく逸脱してしまう。
そこで、修正するファイルや対象を明確に制限する。
さらに、修正回数にも上限を設定する。
例えば3回失敗したら、同じタスクを繰り返すのではなく、上位の計画を見直す。
なぜなら、何度修正しても成功しない場合、問題は実装ではなくタスク設計にあるかもしれないから。
失敗を繰り返すAIに必要なのは、さらに多くの修正回数ではなく、計画そのものの再評価かもしれない。
⑦ AIエージェントが毎回同じ失敗をする理由
ここからが、さらに重要な部分。
多くのAIエージェントシステムは、作業中の失敗を修正する仕組みを持っている。
しかし、次回の作業に失敗から学んだことを引き継ぐ仕組みがない。
そのため、翌日も翌週も同じミスを繰り返す。
例えば、あるタスクで特定の引数を変更してしまい、テストに失敗したとする。
AIエージェントが修正し、最終的には成功した。
しかし、次のタスクを開始すると、その教訓は失われている。
再び同じ引数を変更し、同じエラーが発生する。
これでは自動化できていても、システム全体は改善していない。
そこで必要なのが、2種類のフィードバック。
1つ目：Correction Edge（修正経路）
失敗した成果物を元のWorkerに返し、その場で修正する。
現在進行中の作業を成功させるための仕組み。
2つ目：Learning Edge（学習経路）
作業から得られた知見を、次回以降のタスク設計に反映する。
例えば、
「既存の引数名は変更しない」
「認証処理には必ずリダイレクトテストを含める」
「この種類のファイルは同時編集しない」
こうした再利用可能な制約を記録する。
重要なのは、単純に成果物を保存することではない。
成功や失敗から得たルールを、次の仕事の分割方法や実行条件に反映すること。
これによって、毎回同じ場所からスタートするのを防げる。
Claude Codeで考えるなら、プロジェクトのルールファイルやタスク設計用のドキュメントなどに、検証済みのルールを引き継ぐ設計が考えられる。
ただし、誤った学習内容を保存すると、今度はその間違いが繰り返されてしまう。
だから、保存するのは検証できた事実や制約に限定する。
⑧ 承認する基準はAIの自信ではなく、失敗したときの影響
AIエージェントの自動化を進めると、次の問題が出てくる。
「どこまでAIに自動実行させるべきなのか？」
多くのシステムでは、AIが算出した信頼度に基づいて判断しようとする。
例えば、
信頼度95%以上なら自動実行。
80〜95%なら追加レビュー。
80%未満なら人間が確認。
しかし、この方法には問題がある。
AI自身の信頼度は、実際の正確性と一致するとは限らない。
それより重要なのが、失敗したときの影響範囲と復旧の難しさ。
作業を3種類に分ける。
低リスク：簡単に元に戻せる変更
文章の修正。
単体テストの追加。
独立した小さな関数の修正。
問題が発生しても、変更を取り消せば元に戻せる。
十分な検証条件を満たしている場合は、自動実行に適している。
中リスク：元に戻せるが影響範囲が広い変更
複数の機能が利用する共通ライブラリ。
データ構造の変更。
複数のシステムに影響する修正。
こうした作業では、単純なテスト結果だけでなく、変更の影響範囲や実行履歴も確認する。
高リスク：元に戻すのが難しい変更
本番データの削除。
不可逆なデータ移行。
実際の資金移動。
重大な権限変更。
こうした作業では、AIがどれほど自信を持っていても、自動承認しない。
人間の明示的な確認を必須にする。
ここで重要なのは、
AIが正しいと思っているかではなく、間違っていた場合に何が起きるか。
という視点。
この基準で承認フローを設計すると、低リスクな作業を効率化しながら、重大なミスを防ぎやすくなる。
⑨ Claude Codeで実践するなら、まず何を作ればいいのか？
ここまでの考え方は、Claude Codeでも応用できる。
ただし、Claude Codeに「自動化して」と指示するだけで、こうした仕組みがすべて完成するわけではない。
必要なのは、タスクの分割方法、検証条件、差し戻しのルール、結果の保存先を設計すること。
例えば、コードレビューを自動化したい場合。
まず、Claude Codeにレビュー対象のリポジトリを分析させる。
次に、作業を分割する。
Worker A：セキュリティの問題を調査。
Worker B：パフォーマンスの問題を調査。
Worker C：テストの不足を調査。
Worker D：コード構造の問題を調査。
それぞれ独立して調査を実行する。
各Workerには、指摘内容だけでなく、対象ファイル、該当箇所、問題の根拠も出力させる。
そして、通常のコードでレポートを統合し、重複する指摘を整理する。
さらにGateで検証する。
実在するファイルを参照しているか。
該当箇所が正しいか。
根拠が提示されているか。
検証できない指摘は再調査に戻す。
十分な根拠がある問題だけを最終レポートにまとめる。
最後に、人間が重要な修正方針を確認する。
これなら、人間が4体のWorkerそれぞれの途中経過を逐一監視する必要はない。
最終的な判断材料をまとめて確認できる。
⑩ Claude Codeに渡すなら、このプロンプトから始める
次のような指示をベースにすると、ループとグラフの考え方を取り入れたワークフローを設計しやすい。
Claude Code用プロンプト：
あなたはAIエージェントシステムの
アーキテクトです。

これから実行するタスクを、
Loops（ループ）と
Graphs（グラフ）の原則に基づいて
設計してください。

【目的】
複雑な作業を複数のタスクに分割し、
可能な部分は並列処理しながら、
各成果物を客観的に検証すること。

【設計ルール】

1. 最初に最終成果物と
   合格条件を定義する。

2. 作業を独立した単位に分割する。

3. 各タスクの入力と出力、
   依存関係を明確にする。

4. 依存関係がないタスクは
   並列実行できるようにする。

5. 判断が必要な処理は
   AIエージェントに担当させる。

6. 集計、比較、重複削除など、
   決定的な処理は通常のコードで行う。

7. 各タスクには検証可能な
   合格条件を設定する。

8. 検証に失敗した場合は、
   失敗したタスクだけを修正する。

9. 差し戻す際には、
   失敗理由、証拠、修正範囲を
   必ず指定する。

10. 修正は最大3回までとし、
    解決しない場合は計画を見直す。

11. 成功や失敗から得た
    検証済みのルールを記録する。

12. 次回以降のタスク分割に、
    保存したルールを反映する。

13. 本番データの削除、送金、
    不可逆な変更などは
    人間の明示的な承認を必須とする。

14. 最終成果物には
    テスト結果、変更内容、
    未解決の問題を添付する。

【出力形式】

STEP 1：タスク全体の分析

STEP 2：ノードの分割設計

STEP 3：依存関係の整理

STEP 4：並列実行の計画

STEP 5：各ノードの合格条件

STEP 6：失敗時の修正ループ

STEP 7：結果の統合方法

STEP 8：人間の承認ポイント

STEP 9：改善ルールの保存方法

STEP 10：実装計画

まず設計案を提示してください。

承認が必要な操作については、
許可を得るまで実行しないでください。
このプロンプトは、AIエージェントのワークフローを設計するための出発点。
実際に自動実行するには、必要なツール、権限、検証スクリプト、実行環境を整える必要がある。
⑪ 最初から巨大なAIエージェントシステムを作らない
ここまで読むと、何十体ものエージェントを連携させる大規模な仕組みを作りたくなるかもしれない。
しかし、最初からそこまで複雑にする必要はない。
むしろ、小さなワークフローから始めた方が改善しやすい。
おすすめの順番は次のとおり。
STEP 1：Gateを作る
まずは何をもって成功とするか決める。
テストや検証条件を整える。
STEP 2：タスクを分割する
1つの仕事を、独立した複数の作業に分ける。
STEP 3：並列実行を導入する
依存関係のない仕事を同時に実行する。
STEP 4：失敗時の差し戻しを作る
失敗したノードだけを再実行できるようにする。
STEP 5：学習経路を追加する
成功・失敗から得られた制約を記録し、次の作業に活かす。
この順番が重要。
特にGateがない状態で並列化だけ進めると、検証できていない成果物が大量に生成される可能性がある。
まず品質を判断できる仕組みを作る。
そのうえで処理速度を改善する。
最後に、繰り返しの作業で得られたルールを蓄積する。
⑫ AIエージェントを管理する人から、AIエージェントの仕組みを設計する人へ
これまでのAI活用では、プロンプトを書く能力が重視されてきた。
どれだけ明確な指示を出せるか。
どれだけ優れたモデルを選べるか。
どれだけ大量のコンテキストを渡せるか。
もちろん、これからも重要なスキル。
しかし、複数のAIエージェントを使うようになると、それだけでは限界がある。
必要になるのは、仕事そのものを設計する能力。
どのタスクを独立させるか。
何を並列実行するか。
どの処理をAIではなくコードに任せるか。
どこに検証を設置するか。
失敗した場合に、どこまで戻すか。
どんな教訓を次回に引き継ぐか。
そして、どの判断だけを人間に残すか。
この設計ができれば、AIエージェントを増やすほど監視が大変になる状態から抜け出せる可能性がある。
最終的に目指すのは、すべての工程を人間が確認するシステムではない。
AIが自分で処理を進め、検証可能な仕事は自動で完了し、リスクの高い判断だけ人間に渡すシステム。
人間の仕事は、AIが書いたすべてのコードを逐一チェックすることから、目的・制約・品質基準・重要な意思決定を管理することへと変わっていく。
最後に、覚えておきたい考え方が3つある。
1. 検証結果が次の処理を変えないなら、それは単なるレポートでしかない。
失敗を検出するだけでは意味がない。
その結果を使って、修正や差し戻しが実行される必要がある。
2. 失敗したタスクだけを修正し、正しい成果物は維持する。
全体を何度もやり直すと、コストが増えるだけでなく、正しかった部分まで壊れる可能性がある。
3. 失敗から得られた教訓を次回に引き継ぐ。
毎回同じ失敗を繰り返すなら、どれだけ自動化してもシステムは改善しない。
本当に重要なのは、失敗を修正することだけではなく、失敗が再発しにくい仕組みを作ること。
結局、これからのAIエージェント活用で差がつくのは、単に高性能なモデルを使う人ではない。
AIエージェントが正しく働くための仕組みを設計できる人。
ループで各タスクの品質を高める。
グラフで仕事全体を最適化する。
Gateで成果物を検証する。
Learning Edgeで改善ルールを蓄積する。
そして、人間は最後の重要な判断に集中する。
AIエージェントを1体ずつ操作する時代から、AIエージェントのチームを設計・運用する時代へ。
この考え方は、
Claude Codeで本格的な自動化を目指すなら、
間違いなく押さえておきたい。
解説や、
より使えるようになるための方法を完全解説👇
https://t.co/1y3Sog98pV
記事の公開をご希望の場合
Plusにアップグレード

---
