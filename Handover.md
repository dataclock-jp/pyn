# 引継ぎ — Synthesis from HTML and JSON

*Synthesis from HTML and JSON / 最終更新 2026-12-21(t-33 まで完了・v2.0.0。物理の層を ppyn に分けた。続きは backlog から)*

> このファイルは Handover.pyn から生成されています(手で編集しないこと)。 生成: `python -m tools.handover_to_pyn`

## <a id="meta"></a>この文書について

<sub>`meta` `meta`</sub>

- `agent_entry_point`: `"AGENTS.md(正本は docs/agents.pyn)。CLAUDE.md はそこへの案内"`
- `check_command`: `"python -m pyn check samples/auth-spec.pyn"`
- `ci`: `".github/workflows/ci.yml(pytest 3.11 / 3.14・生成物の追従・ID 消失検出・.pyn の check・install ジョブ = Ubuntu / Windows で pip install してリポジトリの外から動かす)"`
- `cli_usage`: `"pyn {json|a|b|html|md|check|repair|patch|id} <file> [-o OUT](pip で入れた場合。このリポジトリの中では python -m pyn)"`
- `code_size`: `"pyn/ 6203行 + tools/ 352行 + tests/ 5254行(本体は標準ライブラリのみ)"`
- `comment_policy`: `"# コメントは作業メモ。正準形に保存されないため射影の再生成で消える(警告あり)。残したい理由は散文ブロックか note: 属性へ(d-02)"`
- `console_note`: `"CLI と tools/ は標準出力・標準エラーも常に UTF-8・LF で書く(ファイル出力と同じ。t-19 / t-21 / t-22)。PYTHONIOENCODING の指定は不要"`
- `created`: `2026-08-26`
- `docs_command`: `"python -m tools.build_docs [--check]"`
- `dogfooding_note`: `"Handover.pyn が正本。.md / .html / build/*.json は生成物であり手で編集しない(t-16 で JSON 正本から反転)"`
- `editor_support`: `"editors/vscode(TextMate 文法。入れ方は editors/vscode/README.md)"`
- `extensions`: `"python -m pyn.{knowledge|xrefs|impact|guardrails|intake|query|db}(本体の構文・正準形は変えない拡張。仕様は docs/db.md・docs/query.md・docs/knowledge-intake.md ほか)。物理の層は 2.0.0 で別のパッケージ ppyn に分けた(d-06)"`
- `format_name`: `"PYN / 拡張子 .pyn(q-02 で確定)"`
- `git`: `true`
- `id_policy`: `"ID は python -m pyn id で採番し、一度振ったら変えない。消えると tools/check_ids が CI で落とす。廃止は retired-ids.txt に記録(t-17)"`
- `install_command`: `"pip install git+https://github.com/dataclock-jp/pyn.git"`
- `language`: `ja`
- `last_session`: `"2026-12-21(t-33 まで完了・v2.0.0。物理の層を ppyn に分けた。続きは backlog から)"`
- `license`: `"MIT(LICENSE)"`
- `project`: `"Synthesis from HTML and JSON"`
- `prose_dialect_doc`: `"docs/prose-dialect.pyn(正本)/ docs/prose-dialect.md(生成物)"`
- `python`: `"3.11 以上(CI は 3.11 / 3.14)。本体は標準ライブラリのみ(外部依存なし)"`
- `regenerate_html_command`: `"python -m tools.handover_to_pyn  (Handover.pyn → Handover.md / build/Handover.canonical.json / Handover.html)"`
- `repo`: `"https://github.com/dataclock-jp/pyn(public / 既定ブランチ main)"`
- `resume_entry_point`: `"このファイルを読む → task ノードで status=todo を探す → 無ければ backlog の候補から選ぶ"`
- `schema_command`: `"python -m tools.build_schema [--check]"`
- `status`: `all_planned_tasks_done__ready_to_hand_over`
- `tag`: `v2.0.0`
- `test_command`: `"python -m pytest tests -q"`
- `tests_passing`: `1099`
- `version`: `"2.0.0(pyn.__version__ が唯一の源)"`

**このファイルが正本(canonical)です。** `Handover.md` / `Handover.html` / `build/Handover.canonical.json` は `python -m tools.handover_to_pyn` の生成物で、手では編集しません。

書き換えは `python -m pyn patch Handover.pyn --ops ops.json` が安全です(ID 宛なので行番号がずれても当たり、失敗時は文書が変更されません)。

なお `#` コメントはパッチや整形で消えます。残したいことは、この散文のようにデータとして書いてください(d-02)。

このリポジトリの外でも、3 つのプロジェクトが pip で入れた pyn で `.pyn` を運用している(名前はここに書かない)。pyn の整形や書き出しを変えると、それらの文書に次に patch を当てたとき一度だけ差分が出る([出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19) の空行、正準化による属性の並べ替え)。pyn を直して push したら、使う側では `pip install --user --upgrade --force-reinstall "git+https://github.com/dataclock-jp/pyn.git"` で入れ直す(バージョンが同じだと入れ替わらないことがある)。1.2.0 は 2026-11-15 に入れ替え済み。1.2.0 は正準形の整形を変えていないので、1.1.1 で一度 patch を当てた文書に新しい差分は出ない。1.3.0 / 1.4.0 も正準形の整形を変えていない(足したのは検索の拡張 [複数文書の検索(pyn.query)— 検索語を含む文を、一つの PYN 文書として射影する](#t-27) と SQLite への射影 [検索の段階 2: 正準形を SQLite へ射影する(pyn.db)](#t-28) だけ)。1.4.1 は `pyn check` に知らせを足し([check が、次の patch で入る整形を先に知らせる](#t-29))、通読で見つけた欠陥とセキュリティの穴を直した([通読で見つけた欠陥とセキュリティの穴を直す](#t-30))。正しく書かれた文書の整形は変わらない。変わるのは、これまで壊れていた入力の扱いだけである(属性値の CR は `\r` と書く・桁の多い小数を丸めない・NaN と Infinity は断る)。使う側での入れ替えはまだ。

**1.5.0 は、読み方を 3 つ変えた([仕様の判断が要るとして残した 4 件を直す(参照の終わり / 重複属性 / rename / 行またぎ)](#t-31))。** 使う側で入れ替える前に知っておくこと。

- 同じ属性を 1 つのノードに 2 回書いた文書は、読めなくなる(以前は後勝ち)。`pyn check` が行番号を言うので、どちらかを消す
- 参照は英数字か `_` で終わる。末尾が `.` か `-` の ID を参照していた文書は、リンク切れになる
- URL の中の `@` は参照でなくなる。それを参照のつもりで書いていた文書は、`refs` からその辺が消える

このマシンにある外の文書(このリポジトリのものと合わせて 45 本)では、どれにも当たらなかった。解析の結果・参照・安全検査の所見を、変更の前後で突き合わせて差が無いことを確かめてある。

**1.6.0 は、物理の層 `pyn.physics` を足した([物理の層 PPYN(pyn.physics)を取り込む — 関係表・整合・復元・時間の流れ](#t-32))。読み方は変えていない。** 本体(パーサ・正準形・patch・`pyn check`)のコードは 1.5.0 と同じで、使う側の文書に差分は出ない。`pyn.physics` は、根に `ppyn` 属性を持つ文書にだけ働く、任意で使う実験的な層である。

**2.0.0 は、物理の層 `pyn.physics` を取り除いた([物理の層を別のリポジトリ ppyn に分ける / v2.0.0](#t-33) / [物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る](#d-06))。読み方と整形は変えていない。** 物理の層は、別のパッケージ ppyn(https://github.com/dataclock-jp/ppyn)に移した。`pyn.physics` を使っていなければ、入れ替えても何も変わらない。使っていたなら ppyn を入れ(`pip install git+https://github.com/dataclock-jp/ppyn.git`)、`python -m pyn.physics` を `python -m ppyn` に、`from pyn import physics` を `from ppyn import physics` に変える(関数の名前は同じ)。

## <a id="goal"></a>JSONとHTMLの良いとこ取りをする、Python風の文書形式 PYN(.pyn)を設計・実装する

<sub>`goal` `goal`</sub>

### <a id="goal.criteria"></a>完了条件

<sub>`criteria` `goal.criteria`</sub>

- 3つの弱点(インデント脆弱性/インライン表現/エコシステム)を止揚した仕様が確定している
- 正準形JSON ⇄ .pyn射影 の可逆フォーマッタが動く
- 参照(`@id`)を解決するHTMLレンダラが動く
- サンプル仕様書1本が .pyn → JSON → HTML と往復できる

## <a id="readme-start"></a>30秒で再開するには

<sub>`section` `readme-start`</sub>

```bash
python -m pytest tests -q                    # 1099 passed を確認
python -m pyn check Handover.pyn             # 往復・参照・schema の検証
python -m tools.handover_to_pyn              # Handover.md / .html を再生成
```

**直近の終了点(2026-12-21)**: **v2.0.0**。物理の層 PPYN(`pyn.physics`)を、別のリポジトリ ppyn(https://github.com/dataclock-jp/ppyn)に分けた([物理の層を別のリポジトリ ppyn に分ける / v2.0.0](#t-33) / [物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る](#d-06))。本体は標準ライブラリだけで書く約束を守り、ppyn は pyn に依存して、計算の道具を選ばない(numpy を必須にする)。`pyn.physics` が無くなったので版の先頭を上げたが、文書の読み方と整形は変えていない。使う側の文書に差分は出ない。ppyn が使う pyn の名前は、公開 API として `tests/test_public_api.py` で固定した(`AGENTS.md` の「外から使ってよい名前」)。その前の 1.6.0 で物理の層を足した経緯は [物理の層 PPYN(pyn.physics)を取り込む — 関係表・整合・復元・時間の流れ](#t-32) と [第10セッション — 物理の層 PPYN と README の状態(t-32 / v1.6.0)](#history.s10)、このセッションで記録を現状に合わせたこと(`f5c375f`)は [第11セッション — 記録の追いつきと、物理の層の分離(t-33 / v2.0.0)](#history.s11) にある。続きは [着手候補](#backlog) から選ぶ。いちばん価値が高いのは引き続き [実運用で3つの指標を測る(いちばん価値が高い)](#backlog.trial)。ほかの候補は 2026-11-22 に方針を決めてあり([承認記録の真正性を担保するか決める](#backlog.approval-auth) は設定で塞ぐ、[PyPI に出すか決める](#backlog.pypi) と [エコシステムの穴を埋めるか決める](#backlog.ecosystem) は保留、[見送り: `##` を「直後のノードに結合する注記」にする案](#backlog.note-syntax) は見送り)、すぐに手を付けるものは残っていない。物理の層の続きは ppyn の側の仕事で、その計画と経緯は ppyn の `Handover.pyn` にある(ここには写さない)。

**AI に作業させるなら、まず `AGENTS.md` を読ませてください**(Claude Code / Codex CLI 共通の操作ガイド。正本は `docs/agents.pyn`)。

そのままAIに投げるなら:

> `Handover.pyn` を読んで、`task` ノードで `status` が `todo` のものから続けてください。無ければ `backlog` の候補を見てください。

**予定していたタスクは全部終わっています(t-01〜t-33)。** 未解決の問いもありません。
いま何をするかは [着手候補](#backlog) にまとめてあります。経緯を追いたいときは [これまでの経緯(セッション単位)](#history)、
判断の理由を知りたいときは各 `decision` / `synthesis` ノードを見てください。

## <a id="readme-now"></a>いま何が動くか

<sub>`section` `readme-now`</sub>

```bash
python -m pyn json  samples/auth-spec.pyn    # 正準形JSONへ
python -m pyn a     samples/auth-spec.pyn    # 投影A(インデント形)へ
python -m pyn b     samples/auth-spec.pyn    # 投影B(フラット形)へ
python -m pyn html  samples/auth-spec.pyn -o out.html
python -m pyn md    samples/auth-spec.pyn -o out.md
python -m pyn check samples/auth-spec.pyn    # 往復 + 参照 + schema の検証
python -m pyn repair broken.pyn              # 破損診断(自動適用はしない)
python -m pyn patch doc.pyn --ops ops.json   # ID宛のパッチを当てて射影を再生成
python -m pyn id    draft.pyn                # ID の無い宣言に採番(--dry-run 可)
python -m pyn.query find 承認 --in . --for human -o r.html   # 複数文書の検索(既定は AI 向けの .pyn)
python -m pyn.db build --in . -o pyn.sqlite          # SQLite への射影(sql / restore / verify)

python -m tools.handover_to_pyn              # この引継ぎ文書の再生成(--check あり)
python -m tools.build_schema --check         # schema が model に追従しているか
python -m tools.build_docs --check           # AGENTS.md / README.md / prose-dialect.md の追従
python -m tools.check_ids                    # 一度振った ID が消えていないか
```

pip で入れた環境では `python -m pyn` の代わりに `pyn` と打てる(`pip install git+https://github.com/dataclock-jp/pyn.git`。[pip で入れられるようにする(pyproject.toml)](#t-20))。このリポジトリの中では、作業中のコードが使われるよう `python -m pyn` を使う。

| ファイル | 役割 |
|---|---|
| `pyn/model.py` | **正準形の定義そのもの**。他はすべてこれの射影(t-01) |
| `pyn/parser.py` `pyn/values.py` | `.pyn` → 正準形。投影A/B を自動判別(t-02) |
| `pyn/formatter.py` | 正準形 → 投影A / 投影B(t-03) |
| `pyn/refs.py` | `@id` を辺として抽出、リンク切れ検証(t-05) |
| `pyn/render_html.py` `pyn/render_md.py` | 正準形 → HTML / Markdown(t-06 / t-13) |
| `pyn/repair.py` | 破損検出と修復候補の提示(t-07) |
| `pyn/patch.py` | ID宛のパッチ適用API(t-11) |
| `pyn/schema.py` | JSON Schema の生成と適合検証(t-10) |
| `pyn/autoid.py` | ID の自動採番(t-17) |
| `tools/` | `handover_to_pyn` / `build_schema` / `build_docs` / `check_ids` |
| `pyproject.toml` | pip で入れるための定義。`pyn` コマンド = `pyn.cli:main`(t-20) |
| `editors/vscode/` | シンタックスハイライト(t-09) |
| `docs/agents.pyn` `docs/prose-dialect.pyn` `docs/readme.pyn` | エージェント向け操作ガイド / 散文方言の仕様 / README |
| `.github/workflows/ci.yml` | テスト(3.11 / 3.14)+ 生成物の追従 + ID 消失検出 + install ジョブ |

## <a id="readme-story"></a>この設計に至った物語(会話の要約)

<sub>`section` `readme-story`</sub>

「企画・仕様・引継ぎを HTML でやるか JSON でやるか」から始まり、3つの弱点を弁証法的に止揚してここに至りました。

### <a id="readme-step1"></a>ステップ1 — HTML と JSON はレイヤーが違う

<sub>`section` `readme-step1`</sub>

結論は**二択が偽の問い**だということ。

- **JSON = 状態層**。AI が読み・更新し・Schema で検証する
- **HTML = 提示層**。人間が図と対話で 30 秒で判断する

したがって **正本を JSON に置き、HTML は生成物として吐く**。逆(HTML 正本)は情報が落ちて破綻する。そして **HTML を手で編集しない** — した瞬間に二重管理が始まる。

詳細: [HTML vs JSON はトレードオフではなくレイヤーの違い](#d-00)

### <a id="readme-step2"></a>ステップ2 — Python 風の新形式 PYN を設計

<sub>`section` `readme-step2`</sub>

構文はたった4つ。

```python
# コメント — 編集中の作業メモ(正準形には残らない。t-14)

spec auth "認証システム仕様":       # Type id "title": → ノード宣言(型が第一級)
  task auth-01 "認可エンドポイント":
    est: 3d                          # key: value → スカラー
    depends: []
```

4つめが散文ブロックで、三連引用符の行で開いて同じ行で閉じます。中身は Markdown 素通しなので、JSON のエスケープ地獄を回避できます。

実物は `samples/auth-spec.pyn` にあります。詳細: [新形式 PYN(拡張子 .pyn)の基本構文](#d-01)

### <a id="readme-step3"></a>ステップ3 — 3つの弱点を弁証法的に止揚(★核心)

<sub>`section` `readme-step3`</sub>

正直に挙げた弱点3つを、アンチテーゼとして扱って止揚しました。**3つとも「妥協点を探す」と失敗し、前提を疑うと解けました。**

| # | 反(弱点) | 止揚 |
|---|---|---|
| 1 | インデントは冗長性ゼロで、壊れても検出できない | **構造をインデントから ID へ移す。** インデントは構造の *定義* でなく *投影*。投影A(インデント形/人間用)と投影B(フラット形+`^parent`/AIパッチ用)を可逆変換。ID階層とインデントが**冗長になるので破損を検出・修復できる**。要点は *冗長性を足す* のではなく **既にあった ID を冗長性として使う** こと |
| 2 | 文中に `<a>` を挟むインライン表現ができない | **インラインを「装飾」ではなく「グラフの辺」にする。** 行内記法は自文書のID空間への参照 `@auth-02` だけに限定。パーサが散文から辺を抽出 → HTMLではリンクに解決、JSONでは `refs[]`、**リンク切れは CI で落ちる**。結果、劣化版インラインではなく **HTML が持っていない能力**になった |
| 3 | YAMLで足りるし、エコシステムを全部自作する負債を負う | **新しい「形式」ではなく新しい「射影」として定義する。** 正準形は JSON。`.pyn` はその可逆な表示形式(レンズ)。→ Schema検証・jq・git diff を**継承**でき、自作はフォーマッタ1本+ハイライタ50行だけ。**YAMLとの競合論争が消滅**する |

詳細: [止揚1: 構造をインデントからIDへ移す](#s-01) / [止揚2: インラインを『装飾』ではなくグラフの辺にする](#s-02) / [止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03)

### <a id="readme-step4"></a>ステップ4 — メタ止揚

<sub>`section` `readme-step4`</sub>

3つの反は**同じ根**から出ていました。

> 1 = インデント(書き方)に真実を持たせた
> 2 = 散文(書き方)に意味を埋めた
> 3 = ファイル形式(書き方)を真実だと思った
>
> **= すべて「表記を真実だと見なしていた」**

詳細: [メタ止揚: 3つの反はすべて同じ根から出ていた](#s-meta)

### <a id="readme-conclusion"></a>★ 最終結論

<sub>`section` `readme-conclusion`</sub>

> **真実は「型と ID を持つノードの集合と、その間の辺」である。**
> **インデント形もフラット形も JSON も HTML も、すべて再生成可能な射影にすぎない。**

ステップ1の「JSON正本・HTML生成物」の一段上です。**JSON すら生成物**であり、正本はノードグラフそのもの。この定義を採った瞬間、3つの弱点は「射影の性質」になり、弱点でなくなります。

## <a id="readme-cost"></a>受け入れた代償(実装で守っていること)

<sub>`section` `readme-cost`</sub>

1. **全ノードに一意な ID が必須** ← 代償の本体。`canonicalize` が重複IDを拒否します
2. **正準化の仕様と往復テストが必須** ← `tests/test_roundtrip.py` が担保。**ここが崩れたら設計全体が崩れます**
3. **自動修復は誤修復しうる** ← `pyn/repair.py` は候補を提示するだけで、**決して自動適用しません**

詳細: [止揚が要求する代償(受け入れ済み)](#cost)

## <a id="readme-learned"></a>実装して初めて決まったこと

<sub>`section` `readme-learned`</sub>

- **YAML の暗黙型変換を全面排除。** 型は `true` / `false` / `null` と数値リテラルのみ。`no` `yes` `on` `off` は文字列のまま(ノルウェー問題を仕様から消した)
- **裸の文字列は「書いて読み直すと同じに戻る」場合のみ許す。** `values.is_bare_safe()` が自己検査で判定するので、引用の要否がフォーマッタとパーサで食い違うことが原理的に起こらない
- **`refs` は表層構文に持たせず、散文から毎回導出する。** ゆえに参照の二重管理が発生しない
- **参照抽出はコードスパンとフェンスを除外する。** ドッグフーディングで実際に効きました(`PROGRESS.md` 参照)
- **パッチの宛先は行番号ではなく ID。** t-11 の API は投影Bのテキストを編集せず、正準形に操作を当てて射影を再生成します。インデント幅が変わってもパッチは同じ場所に当たります
- **散文中の Markdown 見出し(`#`)を実際に拒否するようにした。** q-03 の決定は文書にはあったが検証されておらず、Markdown射影(t-13)で見出し階層がノードの深さと二重定義になるため、`canonicalize` で弾くようにしました(フェンス内は対象外)
- **散文ブロックの中に三連引用符だけの行は置けない。** 投影A/B ではその行が散文の終端そのものなので、書けてしまうと往復が壊れます。この引継ぎ文書を正本に取り込む過程で実際に踏みました(`canonicalize` が拒否します)
- **schema も生成物にした。** 正準形の規則を `model.py` と JSON Schema に二度書いていた状態(t-10)を解消し、schema は `build_schema()` の出力に、外部依存なしの検証器で「canonicalize の出力 ⊆ schema 適合」を常時突き合わせています
- **仕様書自身を `.pyn` で書いた。** `docs/prose-dialect.pyn` は「見出しを使いたくなったら子ノードにする」を実演しており、その主張は `tests/test_prose_dialect.py` が1件ずつ実装で裏づけます
- **`#` コメントは正本ではない。** 正準形に保存されないため、`pyn a` / `b` / `json` / `patch` で射影を作り直すと消えます。s-meta に照らせばコメントは表記の側に属するので直しませんが、**黙って消さない**ように CLI が消える行を警告します(t-14)。恒久的に残したい「なぜ」は散文ブロックに書いてください

## <a id="readme-dogfood"></a>ドッグフーディングのメモ

<sub>`section` `readme-dogfood`</sub>

この引継ぎ自体を、決めた原則どおりに運用しています。

- `Handover.pyn` = **正本**(型と ID を持つノードのグラフ)
- `Handover.md` / `Handover.html` / `build/Handover.canonical.json` = **すべて生成物**。手で編集せず `python -m tools.handover_to_pyn` で再生成します
- t-16 で正本が JSON から `.pyn` へ反転し、独自形の `Handover.json` とその変換器は消えました。**正本は `Handover.pyn` / `docs/prose-dialect.pyn` / `docs/agents.pyn` / `pyn/model.py` の 4 つだけ**です
- この文書の更新も `pyn patch` で行っています。ドッグフーディングが引継ぎ文書の運用そのものにまで届いた状態です

## <a id="history"></a>これまでの経緯(セッション単位)

<sub>`history` `history`</sub>

各セッションで何を決め、何を作ったか。判断の理由そのものは `decision` / `synthesis` ノードに、作業の詳細は `PROGRESS.md` にある。

### <a id="history.s1"></a>第1セッション — 設計と中核の実装(t-01〜t-08)

<sub>`session` `history.s1`</sub>

会話で PYN の設計を固め、そのまま自律実行でコアを実装。

- 3つの弱点(インデント脆弱性 / インライン表現 / エコシステム)を弁証法的に止揚し、[メタ止揚: 3つの反はすべて同じ根から出ていた](#s-meta) に到達
- 正準形スキーマ、パーサ、投影A/B フォーマッタ、往復プロパティテスト、参照解決、HTMLレンダラ、破損診断まで
- **テスト 420 件。** 実装言語は Python、外部依存ゼロ([実装言語は? (Python / TypeScript)](#q-01))

このとき既に「`Handover.md` だけ手書き」という [HTML vs JSON はトレードオフではなくレイヤーの違い](#d-00) 違反が自己申告されていた。

### <a id="history.s2"></a>第2セッション — パッチAPIと Markdown 射影(t-11 / t-13)

<sub>`session` `history.s2`</sub>

引継ぎの推奨どおり t-11 → t-13 を実施。

- **パッチは正準形に当てる**と決めた。投影Bのテキストを編集するのではなく、ID 宛の操作を正準形へ当てて射影を作り直す([投影B へのパッチ適用 API](#t-11))
- Markdown 射影を足し、`Handover.md` を生成物にした。手書き本文は正本へ移設([Markdown 射影(.md の生成)](#t-13))
- 途中で仕様の穴が2つ露見: 散文中の見出し禁止が検証されていなかった / 散文に三連引用符だけの行は置けない。どちらも `canonicalize` で弾くようにした
- **テスト 482 件。**

### <a id="history.s3"></a>第3セッション — 形式名の確定と、二重定義の解消(q-02 / t-10 / t-12)

<sub>`session` `history.s3`</sub>

- 形式名を **PYN / 拡張子 `.pyn`** で確定([形式名を PYN、拡張子を .pyn で確定してよいか](#q-02))
- `schema/canonical.schema.json` を手書きから **`pyn/model.py` からの生成物** へ。外部依存なしの検証器で「canonicalize の出力 ⊆ schema 適合」を常時突き合わせる([canonicalize の検証を JSON Schema と接続する](#t-10))
- 散文 Markdown 方言を仕様として明文化。仕様書自身を `.pyn` で書き、主張を1件ずつテストで裏づけた([散文Markdown方言の仕様書化](#t-12))
- **テスト 599 件。**

### <a id="history.s4"></a>第4セッション — 外に出す(t-09 / リポジトリ化 / t-15)

<sub>`session` `history.s4`</sub>

- VS Code シンタックスハイライト([VS Code シンタックスハイライト(TextMate文法)](#t-09))。TextMate エンジンは動かせないので、実物のサンプル全行が想定どおり拾われるかをテストで検証
- `git init` → **GitHub (dataclock-jp/pyn, private)** へ push。CI を実在させ、設計文書が繰り返し言っていた「リンク切れは CI で落ちる」を事実にした
- Codex CLI など他エージェント向けに `AGENTS.md` を追加(正本は `docs/agents.pyn`)。patch の ops 一覧がそれまで docstring にしかなかったのが最大の欠落だった([AI エージェント向けの操作ガイドを置く](#t-15))
- **テスト 653 件。**

### <a id="history.s5"></a>第5セッション — 正本の反転と ID 規律(d-02 / t-16 / t-17 / v1.0)

<sub>`session` `history.s5`</sub>

- 「コメントを各形式のコメントへ射影できないか」という問いに **保存しない**と判断([コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02))。見送った案も記録してある
- **正本を `Handover.json` から `Handover.pyn` へ反転**([正本を Handover.json から Handover.pyn へ反転する](#t-16))。293行の変換器が 95行の射影生成だけになり、この文書の更新自体が `pyn patch` でできるようになった
- 区切りとして **タグ `v1.0`** を打った
- ID 規律を機械で支える二段構え([ID 規律を機械で支える(採番 + 消失検出)](#t-17)): `pyn id` で採番し、`tools/check_ids` で「一度振った ID が消えていないか」を CI で見張る
- **テスト 679 件。**

### <a id="history.s6"></a>第6セッション — 外部での実運用と公開(t-18 / t-19 / public / t-20 / t-21)

<sub>`session` `history.s6`</sub>

外部プロジェクトで PYN を実際に使ってもらい([実運用で3つの指標を測る(いちばん価値が高い)](#backlog.trial) の最初の例)、そこで踏んだ不具合を直したうえで、リポジトリを公開した。

- `patch --dry-run` が黙って無視され、試運転のつもりで原本が上書きされていた。読まないフラグ全般を終了コード 2 で断るようにした([効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18))
- 標準出力が cp932 のパイプで落ちる件と、patch で手書きの空行が詰まる件を直した([出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19))。エージェントは出力を必ずパイプで受けるので、前者は確実に落ちる経路だった
- 見つかったのはどれも**形式ではなく CLI の不具合**で、テストは通っていた。外で使われて初めて出る種類のもの。`#` コメントが patch で消える件([コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02))は仕様どおりだが、手でコメントを戻す作業はこのセッションでも 2 回起きた
- 公開の準備として `README.md`(正本 `docs/readme.pyn`)と `LICENSE`(MIT)を足した([README.md を射影として足す](#backlog.readme))
- 公開前に、外部プロジェクト名・個人のハンドル・ローカルパスを**全履歴から**消した(`git filter-repo`)。push 済みの履歴は HEAD で直しても消えないため、リポジトリを作り直し、旧リポジトリは private のまま別名で保管している。**コミットの SHA はこのセッションより前のものもすべて変わった**(タグ `v1.0` も付け直し)。それ以前の clone は履歴がつながらないので clone し直すこと
- `dataclock-jp/pyn` を **public** にした
- 続けて、pip で入れられるようにした([pip で入れられるようにする(pyproject.toml)](#t-20))。インストールした環境で `pyn check` が schema ファイルを見つけられない穴があり、CI に「リポジトリの外で動かす」ジョブを足して塞いだ
- CLI の書き出しを OS によらず LF にした([CLI の書き出しを OS によらず LF にする](#t-21))。Windows では CRLF になっていた
- **テスト 709 件。**

### <a id="history.s7"></a>第7セッション — 小物の片付けと、知識管理の拡張(t-22〜t-26 / v1.2.0)

<sub>`session` `history.s7`</sub>

前半は [着手候補](#backlog) から、すぐ片付く小物を 2 件。後半は、オーナーが ChatGPT と議論しながら作らせた拡張を検証して取り込み、その先の段階まで進めた。

- `tools/` のメッセージも UTF-8・LF で出すようにした([tools/ のメッセージも UTF-8 で出す](#t-22))
- `docs/*.pyn` の先頭の `#` コメントをやめ、同じ注記を生成物の先頭に出すようにした([docs/*.pyn の先頭コメントを生成物側の注記に移す](#t-23))
- ChatGPT の実験版 v0.3(知識関係・文書間リンク・影響分析・安全検査)を取り込んだ([ChatGPT の実験版 v0.3(知識関係・文書間リンク・影響分析・安全検査)を取り込む](#t-24))。本体には手を入れない追加だったが、Windows で落ちるテストと cp932 で落ちる CLI があった
- ChatGPT が指摘した「HTML 射影が `javascript:` のリンクを出す」を直した([HTML 射影で危険な URL スキームをリンクにしない](#t-25))
- 記憶する前に出典・信頼性・既存知識との矛盾を評価し、承認されたものだけを反映する `pyn.intake` を実装した([知識の取り込み審査(pyn.intake)— 記憶する前に評価し、承認されたものだけを反映する](#t-26) / [知識は記憶する前に審査し、承認されたものだけを反映する](#d-03))。バージョンを **1.2.0** に上げた
- 作業中、シェル経由の置換でバックスラッシュが減る事故が 2 回起きた(1 回は NUL 文字がソースに入った)。[次にやること](#actions) に書いてある注意は正しく、置換はファイルに書いたスクリプトで行うこと
- **テスト 886 件。**

### <a id="history.s8"></a>第8セッション — 複数文書の検索と SQLite への射影(t-27 / t-28 / v1.3.0 / v1.4.0)

<sub>`session` `history.s8`</sub>

オーナーから「検索語を引数にして、それを含む文が射影されるデータベース機能は作れるか。ノードと辺があるのだからリレーショナル DB にもできるのでは」という問いがあった。どちらも射影として足せると答え、段階 1(DB なしの検索)から実装し、続けて段階 2(SQLite への射影)まで進めた。

- 検索結果を一つの PYN 文書として返す `pyn.query` を足した([複数文書の検索(pyn.query)— 検索語を含む文を、一つの PYN 文書として射影する](#t-27) / [検索結果も PYN 文書として返し、人と AI で射影と保護の既定値を変える](#d-04))。人は HTML、AI は `.pyn` で読む
- 人からの検索と AI からの検索を `--for` で区別した。自己申告であって認証ではないので、変わるのは射影と保護の既定値だけ。エージェントに `--for human` を付けさせないことを `AGENTS.md` に書いた
- 安全検査をファイル単位からノード単位に移した。この引継ぎ文書自身がファイル単位の検査では隔離される
- 段階 2 として、正準形を SQLite へ射影する `pyn.db` を足した([検索の段階 2: 正準形を SQLite へ射影する(pyn.db)](#t-28) / [SQLite への射影も生成物にとどめ、往復で射影であることを保証する](#d-05))。DB は生成物で読み取り専用。往復テストで射影であることを保証し、段階 1 の検索も DB から同じ結果で引ける
- バックスラッシュの事故がまた起きた。「スクリプトをファイルに書く」だけでは防げない(ファイルの中の文字列リテラルもエスケープ処理である)とわかったので、経路と防ぎ方を `AGENTS.md` に節として書いた
- v1.3.0(段階 1)を打ってから段階 2 に進み、**v1.4.0** にした
- **テスト 972 件。**

### <a id="history.s9"></a>第9セッション — 整形の予告・CI の版上げ・通読による欠陥とセキュリティの修正(t-29〜t-31 / v1.4.1 / v1.5.0)

<sub>`session` `history.s9`</sub>

`todo` のタスクが無かったので、[着手候補](#backlog) から、オーナーの判断が要らず手元で完結する 2 件を片付けた。

- `pyn check` が、次の patch で入る整形を先に知らせるようにした([check が、次の patch で入る整形を先に知らせる](#t-29))。検証の結果は変えず、知らせるだけ
- CI の action を Node.js 24 対応の版へ上げた([CI の action を Node.js 24 対応の版へ上げる](#backlog.ci-node20))
- 残っている候補は、どれも実運用の結果かオーナーの判断を待つもの([実運用で3つの指標を測る(いちばん価値が高い)](#backlog.trial) / [承認記録の真正性を担保するか決める](#backlog.approval-auth) / [PyPI に出すか決める](#backlog.pypi) / [エコシステムの穴を埋めるか決める](#backlog.ecosystem) / [見送り: `##` を「直後のノードに結合する注記」にする案](#backlog.note-syntax))
- オーナーの依頼でリポジトリを通読し、境界の入力で突いた([通読で見つけた欠陥とセキュリティの穴を直す](#t-30))。テストは通っていたが、書いたファイルを読めなくなる入力・値が黙って変わる入力・安全検査をすり抜ける経路が見つかり、直した。新しいテストは修正前のコードで 41 件落ちる
- 直さなかったものは仕様の判断が要る([参照の終わりと、URL の中の `@` をどう扱うか決める](#backlog.ref-boundary) / [同じ属性を 2 回書いたとき、黙って後勝ちにしない](#backlog.dup-attr) / [rename で、属性の中の ID も張り替えるか決める](#backlog.rename-attrs) / [安全検査の規則が、行をまたぐ書き方に当たらない](#backlog.guard-linewrap))
- v1.4.1 を打ったあと、オーナーの指示で、残した 4 件も直した([仕様の判断が要るとして残した 4 件を直す(参照の終わり / 重複属性 / rename / 行またぎ)](#t-31))。どれも直すと読み方が変わるので、先にこのマシンにある外の文書を読むだけで基準を取り、変更の前後で差が無いことを確かめてから進めた
- **テスト 1094 件。**

### <a id="history.s10"></a>第10セッション — 物理の層 PPYN と README の状態(t-32 / v1.6.0)

<sub>`session` `history.s10`</sub>

オーナーが物理の枠組み(射影等価原理)を検討する中で Claude と作った試作を、本体に手を入れない拡張として取り込んだ。

- 物理の層 PPYN(`pyn.physics`)を足した([物理の層 PPYN(pyn.physics)を取り込む — 関係表・整合・復元・時間の流れ](#t-32))。根に `ppyn` 属性を持つ文書の関係表を検証し、ヒルベルト空間での表現と時間の流れを、関係表から作る。拡張子は分けず `.pyn` のままにした。既存の拡張がそのまま使えるようにするためで、[止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) の「射影として足す」とも矛盾しない
- 同じブランチで、複数の party にまたがる射影(`party: [A, B]`)と、履歴の確率が負のときの指摘を足した
- ブランチ `physics-layer` で作り、このリポジトリで最初の PR(#1)にした。オーナーの判断で版を **v1.6.0** に上げ、スカッシュマージした。本体のコードは 1.5.0 と同じ
- 同じ日に、オーナーの指摘で、README の「状態」が v1.2 のままだったのを v1.6 に直し、1.3〜1.6 で足したものを 1 文ずつ加えた(コードの変更は無い)。版上げのときに見る場所として、過去の版上げのコミットが直した場所しか見ていなかったための見落としである
- **テスト 1293 件。**

### <a id="history.s11"></a>第11セッション — 記録の追いつきと、物理の層の分離(t-33 / v2.0.0)

<sub>`session` `history.s11`</sub>

`Handover.pyn` を読んで再開した。`main` は origin と同じで、終了点のあとの更新は README のコミット 3 本だった。

- 記録が現状に追いついていなかった(テストの件数・終えたタスクの範囲・セッションの経緯)。直して push した(`f5c375f`)。経緯に第10セッション([第10セッション — 物理の層 PPYN と README の状態(t-32 / v1.6.0)](#history.s10))を足すことは、オーナーの別の作業の引継ぎ文書で判断待ちになっていた。知らずに先取りしていたので、オーナーに確かめてから残した
- オーナーから、物理の層を別のリポジトリに分けるべきかという問いがあり、方針が出た([物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る](#d-06))。物理の層を ppyn に移し、版を **2.0.0** にした([物理の層を別のリポジトリ ppyn に分ける / v2.0.0](#t-33))
- ppyn が使う名前を、公開 API としてテストで固定した。本体は標準ライブラリだけ、という約束の外に出る層を、これからは別のパッケージとして作る、という原則も [物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る](#d-06) に書いた
- オーナーの依頼で、README に 2.0 のことを書き足した(ppyn への案内、`pyn.physics` からの読み替え、公開 API、版の固定のしかた)。`docs/readme.pyn` を ID 宛のパッチで直し、`README.md` は作り直した
- **テスト 1099 件。**

## <a id="d-00"></a>HTML vs JSON はトレードオフではなくレイヤーの違い

<sub>`decision` `d-00`</sub>

### <a id="d-00.conclusion"></a>結論

<sub>`conclusion` `d-00.conclusion`</sub>

JSON=状態層(AIが読む/更新する/検証する)、HTML=提示層(人間が判断する)。正本をJSONに置き、HTMLは生成物として吐く。逆向き(HTML正本)は情報が落ちて必ず破綻する。

### <a id="d-00.rationale"></a>根拠

<sub>`rationale` `d-00.rationale`</sub>

- HTMLはトークンの60〜80%がタグとclass名で、AIの再読込コストが高い
- JSONはSchemaで機械検証でき、CIで品質を担保するループが回せる
- JSONはピンポイント更新でき、差分が意味の差分と一致する
- 一方、意思決定者に見せる用途では図・対話を持つHTMLが圧倒的に優位

### <a id="d-00.rule"></a>原則

<sub>`rule` `d-00.rule`</sub>

> HTMLは生成物として扱い、決して手で編集しない(二重管理の起点になるため)

## <a id="d-01"></a>新形式 PYN(拡張子 .pyn)の基本構文

<sub>`decision` `d-01`</sub>

関連: [HTML vs JSON はトレードオフではなくレイヤーの違い](#d-00)

### <a id="d-01.conclusion"></a>結論

<sub>`conclusion` `d-01.conclusion`</sub>

インデント階層 + 4つの記法だけで、HTMLのattribute/childrenとJSONのkey/valueを統一する。

### <a id="d-01.rationale"></a>根拠

<sub>`rationale` `d-01.rationale`</sub>

- インデント+key:valueはLLMが最も大量に学習した形状(Python/YAML)で、長文生成の事故率がJSONより低い
- 括弧・閉じタグ・引用符が消え、JSON比0.6〜0.7 / HTML比1/4程度のトークン量
- task/decision といった型が第一級になり、HTMLのclass名に意味が埋もれる問題が解ける
- コメントは『どのノードに属するか』が決まらないため正準形に載せられない。s-meta に照らせば、コメントは真実(ノードグラフ)ではなく表記の側に属する(t-14 で主張を実態に合わせた)

### <a id="d-01.syntax"></a>構文

<sub>`syntax` `d-01.syntax`</sub>

- `key: value` — スカラー(HTMLのattribute / JSONのkey-value)
- `Type id "title":` — ノード宣言。型が第一級。インデントで子を持つ
- `""" ... """` — 散文ブロック。中身はMarkdown素通し。JSONのエスケープ地獄を回避
- `# ...` — コメント。編集中の作業メモであり、正準形には保存されない。射影を再生成すると消える(恒久的な『なぜ』は散文ブロックに書く)

## <a id="a-01"></a>弱点1: インデントは壊れやすい

<sub>`antithesis` `a-01`</sub>

関連: [新形式 PYN(拡張子 .pyn)の基本構文](#d-01)

### <a id="a-01.problem"></a>問題

<sub>`problem` `a-01.problem`</sub>

インデントは不可視な状態で冗長性がゼロ。2スペースずれてもエラーにならず意味だけが変わる。AIの差分適用やコピペで実際に起きる。

### <a id="a-01.bad-compromise"></a>安易な妥協

<sub>`compromise` `a-01.bad-compromise`</sub>

終端マーカーを足す → 括弧が復活してテーゼの利点が消える

## <a id="s-01"></a>止揚1: 構造をインデントからIDへ移す

<sub>`synthesis` `s-01`</sub>

関連: [弱点1: インデントは壊れやすい](#a-01)

### <a id="s-01.conclusion"></a>結論

<sub>`conclusion` `s-01.conclusion`</sub>

インデントは構造の『定義』ではなく『投影』である。木はIDの親子関係から復元できる。

### <a id="s-01.mechanism"></a>仕組み

<sub>`mechanism` `s-01.mechanism`</sub>

- `projection_A_indented` — 人間が読み書きする形。インデントが親子を表す
- `projection_B_flat` — AIがパッチを当てる形。^parentId で親を明示し、インデントに意味を持たせない
- `formatter` — 投影A ⇄ 投影B を可逆変換する
- `redundancy` — ID階層とインデントが2系統で冗長になるため、破損を『検出でき、自動修復もできる』。括弧のような『壊れたら止まる』冗長性ではなく、チェックサム的な冗長性

### <a id="s-01.example-a"></a>投影A(インデント形)

<sub>`example` `s-01.example-a`</sub>

```
spec auth "認証システム仕様":
  task auth-01 "認可エンドポイント":
    est: 3d
  task auth-02 "トークン交換":
    depends: [auth-01]
```

### <a id="s-01.example-b"></a>投影B(フラット形)

<sub>`example` `s-01.example-b`</sub>

```
spec auth "認証システム仕様"
task auth-01 "認可エンドポイント"    ^auth
  est: 3d
task auth-02 "トークン交換"          ^auth
  depends: [auth-01]
```

### <a id="s-01.key-insight"></a>要点

<sub>`insight` `s-01.key-insight`</sub>

冗長性を足すのではなく、既にあったIDを冗長性として使う

## <a id="a-02"></a>弱点2: インライン装飾ができない

<sub>`antithesis` `a-02`</sub>

関連: [新形式 PYN(拡張子 .pyn)の基本構文](#d-01)

### <a id="a-02.problem"></a>問題

<sub>`problem` `a-02.problem`</sub>

インデント構文では、文中に <a> を挟むような表現が原理的に無理。

### <a id="a-02.bad-compromise"></a>安易な妥協

<sub>`compromise` `a-02.bad-compromise`</sub>

Markdownを丸ごと埋め込む → 行内の意味がただの文字列になり、schemaからもAIからも不可視になる

## <a id="s-02"></a>止揚2: インラインを『装飾』ではなくグラフの辺にする

<sub>`synthesis` `s-02`</sub>

関連: [弱点2: インライン装飾ができない](#a-02)

### <a id="s-02.conclusion"></a>結論

<sub>`conclusion` `s-02.conclusion`</sub>

行内記法は自文書のID空間への参照(`@id` / `§id`)だけに限定する。パーサは散文から辺を実データとして抽出する。

### <a id="s-02.mechanism"></a>仕組み

<sub>`mechanism` `s-02.mechanism`</sub>

- `html_output` — `@auth-02` → <a href="#auth-02">トークン交換</a> に解決(タイトルも自動補完)
- `json_output` — "refs": ["auth-02", "auth-01"]
- `validation` — 参照先が存在しなければエラー。リンク切れがCIで落ちる
- `markdown_passthrough` — 太字・斜体など検証価値のない純装飾はMarkdownに素通し

### <a id="s-02.key-insight"></a>要点

<sub>`insight` `s-02.key-insight`</sub>

『意味を持つ行内』と『意味を持たない行内』を分離した。結果、劣化版インラインではなく、HTMLが持っていない能力(データモデルに参加するインライン)になる。副産物として文書が木からグラフへ昇格する

## <a id="a-03"></a>弱点3: YAMLで足りる / エコシステムがない

<sub>`antithesis` `a-03`</sub>

関連: [新形式 PYN(拡張子 .pyn)の基本構文](#d-01)

### <a id="a-03.problem"></a>問題

<sub>`problem` `a-03.problem`</sub>

新形式はハイライタ・フォーマッタ・差分・schemaを全部自作する負債を背負う。しかもYAMLが8割方できてしまう。

### <a id="a-03.bad-compromise"></a>安易な妥協

<sub>`compromise` `a-03.bad-compromise`</sub>

YAMLで我慢する → 型付きノードと散文の素直さを失う

## <a id="s-03"></a>止揚3: 新しい『形式』ではなく新しい『射影』として定義する

<sub>`synthesis` `s-03`</sub>

関連: [弱点3: YAMLで足りる / エコシステムがない](#a-03)

### <a id="s-03.conclusion"></a>結論

<sub>`conclusion` `s-03.conclusion`</sub>

PYNを独立形式にしない。正準形はJSONとし、.pyn はそれを人間とLLMが扱いやすくするための可逆な表示形式(レンズ)と定義する。

### <a id="s-03.mechanism"></a>仕組み

<sub>`mechanism` `s-03.mechanism`</sub>

- `canonical` — canonical JSON が正本
- `roundtrip` — .pyn ⇄ canonical JSON をバイト安定に往復させる
- `inherited` — JSON Schema検証 / jq / git diff / 各言語のパーサ / エディタのフォールバック を全部継承できる
- `to_build` — 自作が必要なのはフォーマッタ1本 + ハイライタ50行 だけ

### <a id="s-03.key-insight"></a>要点

<sub>`insight` `s-03.key-insight`</sub>

MarkdownがHTMLに対して持つ関係と同じ。YAMLとの競合論争が消滅し、チーム内で採用が全員一致でなくてよくなる(誰かがJSONで直接書いてもよい)

## <a id="s-meta"></a>メタ止揚: 3つの反はすべて同じ根から出ていた

<sub>`synthesis` `s-meta`</sub>

関連: [止揚1: 構造をインデントからIDへ移す](#s-01) [止揚2: インラインを『装飾』ではなくグラフの辺にする](#s-02) [止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) [HTML vs JSON はトレードオフではなくレイヤーの違い](#d-00)

### <a id="s-meta.conclusion"></a>結論

<sub>`conclusion` `s-meta.conclusion`</sub>

真実は『型とIDを持つノードの集合と、その間の辺』である。インデント形もフラット形もJSONもHTMLも、すべて再生成可能な射影にすぎない。

### <a id="s-meta.rationale"></a>根拠

<sub>`rationale` `s-meta.rationale`</sub>

3つの弱点はいずれも『表記を真実だと見なしていた』ことが原因だった(1=インデントに真実を持たせた / 2=散文に意味を埋めた / 3=ファイル形式を真実だと思った)。真実をノードグラフに置いた瞬間、3つとも射影の性質になり、弱点でなくなる。射影は壊れても再生成できる。

### <a id="s-meta.relation-to-d00"></a>d-00 との関係

<sub>`relation` `s-meta.relation-to-d00`</sub>

d-00 の『JSON正本 / HTML生成物』の一段上。JSONすら生成物であり、正本は識別されたノードのグラフそのもの。

## <a id="d-02"></a>コメント(#)は保存しない。残したい「なぜ」はデータとして書く

<sub>`decision` `d-02`</sub>

関連: [止揚2: インラインを『装飾』ではなくグラフの辺にする](#s-02) [正準化の仕様と往復テストが必須](#cost-2) [コメントの位置づけを実態に合わせ、消える前に警告する](#t-14)

### <a id="d-02.conclusion"></a>結論

<sub>`conclusion` `d-02.conclusion`</sub>

`#` は作業メモであり、正準形には入れない。射影を再生成すれば消える(消えるときは警告する)。恒久的に残したい理由は散文ブロックか `note:` 属性に書く —— つまりデータとして書く。

### <a id="d-02.problem"></a>問題

<sub>`problem` `d-02.problem`</sub>

「コメントを JSON / HTML / Markdown それぞれのコメントへ射影できないか」という問いに対する判断。欲求そのもの(宣言の近くに理由を置きたい)は正当。

### <a id="d-02.rationale"></a>根拠

<sub>`rationale` `d-02.rationale`</sub>

- 射影先にコメントとして出しても価値が小さい。JSON に仕様上のコメントはなく(`$comment` は慣習キー)、HTML / Markdown の `<!-- -->` は読者に見えない。見える形にした時点で、それはコメントではなく注記=データである
- 保存しようとすると「そのコメントはどのノードに属するか」が決まらない。前のノードの末尾か、次のノードの頭か、親か、ファイル全体か。move / remove を持つ以上、整形や移動のたびにずれる(YAML のラウンドトリップ実装が実際に苦しんでいる箇所)
- 位置情報を正準形に持ち込むことは cost-2(往復の安定性)を直接危うくする。ここは『崩れたら設計全体が崩れる』と決めた場所である
- コメントに意味を入れるのは、[止揚2: インラインを『装飾』ではなくグラフの辺にする](#s-02) が否定した『意味を表記に埋める』形そのもの。散文と `note:` は schema からも AI からも見えるが、コメントは見えない

### <a id="d-02.rejected"></a>見送った案

<sub>`rejected` `d-02.rejected`</sub>

- 案B: `##` を『直後のノードに結合する注記』として正準形に入れる。結合規則が一意なので cost-2 は壊さないが、得られるのは記法の楽さだけで、能力は散文 / `note:` と同じだった。必要になったら再検討してよい
- 案C: `#` をすべて保存する(ruamel 方式)。位置情報が入り込み往復が不安定化する

### <a id="d-02.rule"></a>原則

<sub>`rule` `d-02.rule`</sub>

> 残したい理由は散文ブロックか `note:` 属性へ。`#` は消えてよいものだけに使う

## <a id="d-03"></a>知識は記憶する前に審査し、承認されたものだけを反映する

<sub>`decision` `d-03`</sub>

関連: [メタ止揚: 3つの反はすべて同じ根から出ていた](#s-meta) [コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02) [ChatGPT の実験版 v0.3(知識関係・文書間リンク・影響分析・安全検査)を取り込む](#t-24) [知識の取り込み審査(pyn.intake)— 記憶する前に評価し、承認されたものだけを反映する](#t-26)

### <a id="d-03.conclusion"></a>結論

<sub>`conclusion` `d-03.conclusion`</sub>

AI が知識体系へ直接書き足す経路を作らない。新しい知識は提案(`proposal`)として出し、`pyn.intake` が出典・信頼性・既存知識との矛盾を評価する。人が承認した記録が今の提案と知識体系に一致するときだけ、ID 宛のパッチとして全か無かで反映する。構文は増やさず、約束事はすべてノードと属性で書く。

### <a id="d-03.rationale"></a>根拠

<sub>`rationale` `d-03.rationale`</sub>

- 記憶することと、記憶から学ぶことは別である(ChatGPT との議論の要点)。検証の無い蓄積は、出典の無い主張や食い違う主張を黙って積み上げる
- 評価は決定的で説明可能にする。所見は規則名と ID だけで出し、本文を写さない(ログも攻撃文の通り道になりうる)
- 提案者に出典の信頼性を自己申告させない。信頼性を決めるのは人で、台帳(`source` ノード)に書く
- 承認記録をダイジェストで提案と知識体系に結びつける。承認後の差し替えも、前提の崩れた承認の使い回しも、反映の直前に断れる
- 反映を `pyn patch` と同じ経路にすれば、全か無か・参照切れの検出・射影の再生成をそのまま継承できる([止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) と同じ考え方)

### <a id="d-03.rejected"></a>見送った案

<sub>`rejected` `d-03.rejected`</sub>

- 出典を `source:` 属性で書く(ChatGPT 版のサンプル): relation の `source`(辺の始点)と名前がぶつかる。出典は `cites` に分けた
- 提案の一部だけを取り込む: 候補どうしが参照し合うと部分集合が壊れやすい。提案をひとまとまりにし、分けたいなら提案を分ける
- 方針の範囲内(approvable)なら自動で反映する: 「承認されたものだけ」に反する。approvable でも承認記録を求める
- 承認記録に署名を付ける: 鍵の管理がこの層の責任を超える。承認者が人であることはホスト側で担保し、着手候補に残した([承認記録の真正性を担保するか決める](#backlog.approval-auth))

## <a id="d-04"></a>検索結果も PYN 文書として返し、人と AI で射影と保護の既定値を変える

<sub>`decision` `d-04`</sub>

関連: [メタ止揚: 3つの反はすべて同じ根から出ていた](#s-meta) [止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) [知識は記憶する前に審査し、承認されたものだけを反映する](#d-03) [HTML 射影で危険な URL スキームをリンクにしない](#t-25) [複数文書の検索(pyn.query)— 検索語を含む文を、一つの PYN 文書として射影する](#t-27)

### <a id="d-04.conclusion"></a>結論

<sub>`conclusion` `d-04.conclusion`</sub>

複数文書の検索(`pyn.query`)は、検索語を含む文を抜き出した **一つの正準形の PYN 文書** を返す。結果の単位は文ではなくノード(ID があるので元の文書へ戻れ、`pyn patch` の宛先になる)。使い手は `--for ai` / `--for human` で区別し、AI には `.pyn` を、人には HTML を既定の射影にする。安全検査はファイル単位ではなく、結果に載せるノード単位で行い、AI 向けでは当たったノードの本文を伏せる。

### <a id="d-04.rationale"></a>根拠

<sub>`rationale` `d-04.rationale`</sub>

- 検索結果を文書にすれば、HTML・Markdown・JSON・`.pyn` の射影も、`pyn check` による検証も、そのまま継承できる([止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) と同じ考え方)。検索のために新しい出力形式を発明しなくてよい
- 抜き出した文の中の参照は、元の文書を指す文書間参照に書き換える。結果に元の ID は無いので、書き換えないとリンク切れになる。書き換えれば、結果の文書も参照の検証を通る
- ファイル単位で隔離すると、攻撃の手口を説明している文書(この引継ぎ文書がそう)がまるごと検索できない。AI に渡る本文がすべて検査済みであることが守るべき線で、それはノード単位の検査で守れる。検査の対象はノード全体にし、文に分けたことで手口がすり抜けないようにした
- 人と AI で困ることが違う。人は一覧性と強調が要り、AI は文脈の小ささと攻撃文が混ざらないことが要る

### <a id="d-04.rejected"></a>見送った案

<sub>`rejected` `d-04.rejected`</sub>

- 結果を文単位の一覧(JSON の配列など)で返す: 元の位置へ戻れず、射影も検証も継承できない
- `--for` を認証にする(人だけが `human` を使える): 仕組みがこの層の責任を超える。[承認記録の真正性を担保するか決める](#backlog.approval-auth) と同じ問題で、区別は既定値の違いにとどめ、`AGENTS.md` でエージェントに `--for human` を付けさせない
- 最初から SQLite に索引を張る: 文書が数百本までなら毎回読んでも足りる。DB 化は段階 2([検索の段階 2: 正準形を SQLite へ射影する](#backlog.query-sqlite))に回した

## <a id="d-05"></a>SQLite への射影も生成物にとどめ、往復で射影であることを保証する

<sub>`decision` `d-05`</sub>

関連: [HTML vs JSON はトレードオフではなくレイヤーの違い](#d-00) [メタ止揚: 3つの反はすべて同じ根から出ていた](#s-meta) [正準化の仕様と往復テストが必須](#cost-2) [検索結果も PYN 文書として返し、人と AI で射影と保護の既定値を変える](#d-04) [検索の段階 2: 正準形を SQLite へ射影する(pyn.db)](#t-28)

### <a id="d-05.conclusion"></a>結論

<sub>`conclusion` `d-05.conclusion`</sub>

正準形を SQLite の表(ノード・属性・散文・辺)へ射影する `pyn.db` を足す。DB は生成物で、読むときは読み取り専用で開き、書き込む文は拒否する。文書を直すのは `pyn patch` で、そのあと作り直す。順序の列と値の型を持たせ、`restore(build(x)) == x` を往復テストで保証する。DB はコミットしない。

### <a id="d-05.rationale"></a>根拠

<sub>`rationale` `d-05.rationale`</sub>

- DB に書けるようにした瞬間、正本が二つになる。[HTML vs JSON はトレードオフではなくレイヤーの違い](#d-00) で「HTML を手で編集しない」と決めたのと同じ理由
- 往復が成り立てば、DB は索引ではなく `.pyn` や JSON と同じ射影になる([メタ止揚: 3つの反はすべて同じ根から出ていた](#s-meta) / [正準化の仕様と往復テストが必須](#cost-2))。成り立たない索引だと、どこまでが文書の内容かが曖昧になる
- エージェントが SQL を組み立てて流すことを前提に、守りを重ねた。読み取り専用で開く・authorizer で読み取り以外を拒否する・文は 1 つ・時間と行数に上限・結果のセルを安全検査する([検索結果も PYN 文書として返し、人と AI で射影と保護の既定値を変える](#d-04) と同じく AI 向けでは伏せる)
- SQLite のファイルはバイト列が安定しないので、ほかの生成物のように「コミットして追従をテストで見張る」ができない。代わりに正準形のダイジェストを記録し、`verify` で古さを確かめる
- 標準ライブラリの `sqlite3` だけで、表・再帰 CTE・FTS5(trigram)の全文索引まで揃う

### <a id="d-05.rejected"></a>見送った案

<sub>`rejected` `d-05.rejected`</sub>

- DB を正本にして `.pyn` を射影にする: [HTML vs JSON はトレードオフではなくレイヤーの違い](#d-00) の逆向き。patch の全か無か・参照切れの検出・往復テストといった資産を捨てることになる
- 辺を正準形に持たせる: 辺は散文と属性から導ける派生値で、正準形の `refs` と同じ扱いにした。DB の `edges` 表も往復には使わない
- 増分の更新: 今の規模では毎回作り直しても足りる。必要になったら `docs.digest` を使って足せる
- 外部の拡張や ORM を使う: 本体は標準ライブラリのみという方針を崩さない

## <a id="d-06"></a>物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る

<sub>`decision` `d-06`</sub>

### <a id="d-06.conclusion"></a>結論

<sub>`conclusion` `d-06.conclusion`</sub>

1.6.0 で本体に入れた物理の層 `pyn.physics` を、別のリポジトリ ppyn に分ける。pyn は標準ライブラリだけで書く約束を守り、物理の層を取り除いて **2.0.0** にする。ppyn は pyn に**依存**して(写して別に育てるのではなく)、その上に物理の層を載せ、標準ライブラリにこだわらない(numpy を必須の依存にする)。ppyn のリポジトリは公開する。方針はオーナーが出し、公開・2.0.0・numpy を必須にすることも、オーナーが決めた(2026-12-21)。

### <a id="d-06.rationale"></a>根拠

<sub>`rationale` `d-06.rationale`</sub>

- **依存が一方向だけだった。** 物理の層が本体から使っていたのは、公開の関数(`parse`・`canonicalize`・`validate_refs` など)と、安全な読み込み(`pyn.guardrails`)と UTF-8 の出力(`pyn.cli`)だけだった。本体の側から物理の層を参照する箇所は無かった。物理の層は、pyn を使う外の利用者と同じ立場にあった
- **版が混ざっていた。** 1.6.0 は物理の層のためだけに上げた版で、本体のコードは 1.5.0 と同じだった。pyn を文書の形式として使うプロジェクトには、関係のない版上げになる。物理の層には、文書の書式の版(`ppyn: 0.2`)も別にあった
- **[止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) の約束とぶつかっていた。** 本体は標準ライブラリだけ、という約束のために、物理の層は固有値分解まで自前で書いており、語が数十個を超える表には向かなかった。表に無い項を補えば整合するかを調べる検査(半正定値計画)は numpy を使うので、入れられなかった
- **目的が違う。** ほかの拡張(knowledge・xrefs・impact・guardrails・intake・query・db)は文書を扱う道具だが、物理の層は PYN を関係表の書き方として借りた、計算の道具である。それでいて、本体で最大のモジュールだった(1216 行、テスト 1293 件のうち 195 件)

### <a id="d-06.rejected"></a>見送った案

<sub>`rejected` `d-06.rejected`</sub>

- **pyn に残し、numpy を任意の依存(`pyn[physics]`)にする**: 版は混ざったままで、「本体は標準ライブラリだけ」の約束が、物理の層の分だけ例外になる
- **pyn を写して別に育てる(フォーク)**: パーサと正準形が 2 つになり、ずれていく。PPYN の文書は `.pyn` なので、同じ pyn で読めることを保ちたい
- **一つのリポジトリに 2 つのパッケージを置く**: 版と依存は分けられるが、保守する人が一人のうちは、リポジトリを分けるのと手間が変わらず、利点が少ない
- **版を 1.7.0 にとどめる**: 使っていたのはオーナーの別の作業だけだったが、公開しているモジュールを消すのは互換性を壊す変更なので、版の先頭を上げた(オーナーの判断)

### <a id="d-06.rule"></a>原則

<sub>`rule` `d-06.rule`</sub>

本体は標準ライブラリだけで書く([止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03))。標準ライブラリの外のものが要る層は、pyn に依存する別のパッケージとして作る。外のパッケージが使ってよいのは、`tests/test_public_api.py` が固定している名前だけである(`AGENTS.md` の「外から使ってよい名前」)。そこにある名前を消したり呼び方を変えたりするのは互換性を壊す変更で、版の先頭の数字を上げる。

## <a id="cost"></a>止揚が要求する代償(受け入れ済み)

<sub>`constraint` `cost`</sub>

関連: [メタ止揚: 3つの反はすべて同じ根から出ていた](#s-meta)

### <a id="cost.note"></a>補足

<sub>`note` `cost.note`</sub>

代償が技術的不可能ではなく『規律』に集約されているのは良い兆候。運用で払える種類のコスト。

### <a id="cost-1"></a>全ノードに一意なIDを振る規律が必須

<sub>`item` `cost-1`</sub>

- `mitigation`: `"ID自動採番で緩和する"`

今回の代償の本体。手書きの気楽さが減る

### <a id="cost-2"></a>正準化の仕様と往復テストが必須

<sub>`item` `cost-2`</sub>

- `mitigation`: `"プロパティベーステスト(t-04)"`

project(canonicalize(x)) == x を保証しないと『射影』を名乗れない。ここを手抜きすると全部崩れる

### <a id="cost-3"></a>自動修復は誤修復しうる

<sub>`item` `cost-3`</sub>

- `mitigation`: `"修復候補を提示して人間に確認させる(t-07)"`

IDからのインデント復元は、曖昧なときに黙って直してはいけない

## <a id="plan"></a>実装計画

<sub>`plan` `plan`</sub>

`status` が `todo` のものを上から実行する。依存は `depends` を参照。

### <a id="t-01"></a>canonical JSON スキーマを確定する

<sub>`task` `t-01`</sub>

- `est`: `1h`
- `status`: `done`

ノードの正準表現を決める: { id, type, title, attrs{}, prose[], refs[], children[] }。JSON Schema を書き、キー順を固定してバイト安定にする。q-03(散文のMarkdown方言)もここで決める。

#### <a id="t-01.result"></a>結果

<sub>`result` `t-01.result`</sub>

schema/canonical.schema.json。キー順 id,type,title,attrs,prose,refs,children に固定、空値は省略、attrs はキー昇順。

### <a id="t-02"></a>PYNパーサ実装(.pyn → canonical JSON)

<sub>`task` `t-02`</sub>

- `depends`: `t-01`
- `est`: `2h`
- `status`: `done`

インデントスタック方式、250〜300行想定。インデント幅の混在はエラーにする。散文は """ ブロックでdedentして取り込む。# はコメント。投影B(^parent)も受理する。

#### <a id="t-02.result"></a>結果

<sub>`result` `t-02.result`</sub>

pyn/parser.py。投影A/B を自動判別。タブ・インデント混在・深さ飛びをエラーにする。

### <a id="t-03"></a>射影フォーマッタ実装(canonical JSON → .pyn 投影A / 投影B)

<sub>`task` `t-03`</sub>

- `depends`: `t-02`
- `est`: `1.5h`
- `status`: `done`

投影A=インデント形(人間用)、投影B=フラット形+^parent(AIパッチ用)。s-01 の中核。

#### <a id="t-03.result"></a>結果

<sub>`result` `t-03.result`</sub>

pyn/formatter.py。投影A(インデント形)/ 投影B(0インデント + ^parent)。

### <a id="t-04"></a>往復プロパティテスト

<sub>`task` `t-04`</sub>

- `depends`: `t-03`
- `est`: `1h`
- `status`: `done`

cost-2 の担保。ランダム生成した木で project(canonicalize(x)) == x を検証。投影A/B間の相互変換も含める。

#### <a id="t-04.result"></a>結果

<sub>`result` `t-04.result`</sub>

tests/test_roundtrip.py。乱数生成した木60本で往復・バイト安定・A⇄B相互変換・冪等性を検証。

### <a id="t-05"></a>参照解決(`@id` / `§id`)とリンク切れ検証

<sub>`task` `t-05`</sub>

- `depends`: `t-02`
- `est`: `1h`
- `status`: `done`

s-02 の実装。散文から `@id` を抽出して refs[] に落とす。存在しないIDはエラー。

#### <a id="t-05.result"></a>結果

<sub>`result` `t-05.result`</sub>

pyn/refs.py。`@id` / `§id` を辺として抽出、コードスパンとフェンスは除外、リンク切れは PynRefError。

### <a id="t-06"></a>HTMLレンダラ(canonical JSON → HTML)

<sub>`task` `t-06`</sub>

- `depends`: `t-05`
- `est`: `1.5h`
- `status`: `done`

型→テンプレートのマッピング。散文はMarkdownレンダ。`@id` は <a href="#id">タイトル</a> に解決。100行程度想定。完成したら Handover.html もこれで生成する。

#### <a id="t-06.result"></a>結果

<sub>`result` `t-06.result`</sub>

pyn/render_html.py。Markdown部分集合 + 参照のリンク解決(タイトル自動補完)。ライト/ダーク対応の自己完結HTML。

### <a id="t-07"></a>ID破損の検出と修復候補の提示

<sub>`task` `t-07`</sub>

- `depends`: `t-03`
- `est`: `1h`
- `status`: `done`

s-01 の実装。ID階層とインデントの不一致を検出し、修復案を提示する(自動適用はしない = cost-3)。

#### <a id="t-07.result"></a>結果

<sub>`result` `t-07.result`</sub>

pyn/repair.py。破損検出 + 修復候補提示。ID命名階層を優先候補に使う。cost-3 に従い自動適用しない。

### <a id="t-08"></a>サンプル仕様書でE2E確認

<sub>`task` `t-08`</sub>

- `depends`: `t-04`, `t-06`, `t-07`
- `est`: `0.5h`
- `status`: `done`

会話中に書いた『認証システム仕様』サンプルを .pyn → JSON → HTML と通す。

#### <a id="t-08.result"></a>結果

<sub>`result` `t-08.result`</sub>

samples/auth-spec.pyn と Handover.json の両方で E2E 確認。`python -m pyn check` も通る。

### <a id="t-09"></a>VS Code シンタックスハイライト(TextMate文法)

<sub>`task` `t-09`</sub>

- `depends`: `t-02`
- `est`: `0.5h`
- `priority`: `low`
- `status`: `done`

50行程度。後回し可。

#### <a id="t-09.result"></a>結果

<sub>`result` `t-09.result`</sub>

editors/vscode(package.json / language-configuration.json / syntaxes/pyn.tmLanguage.json / README.md)。投影A・投影Bの両方を1つの文法で扱い、`@id` は辺としてリンク色にする。true/false/null 以外は定数にしない(YAML の暗黙型変換を採用しないという決定を文法側でも守る)。TextMate エンジンは動かせないため、tests/test_grammar.py が「実物の samples/auth-spec.pyn の各行を想定どおり拾うか」を検証する。

### <a id="t-10"></a>canonicalize の検証を JSON Schema と接続する

<sub>`task` `t-10`</sub>

- `depends`: `t-01`
- `est`: `1h`
- `status`: `done`

現状 canonicalize は独自の検証を持つ。schema/canonical.schema.json と二重定義になっているので、jsonschema で突き合わせるテストを足すか、生成元を一本化する。

#### <a id="t-10.result"></a>結果

<sub>`result` `t-10.result`</sub>

pyn/schema.py。schema/canonical.schema.json を build_schema() の生成物にし、ID/型の正規表現・バージョン・キー順を model.py 由来にした。外部依存なしの検証器 validate() を置き、canonicalize の出力が常に schema へ適合することを乱数文書で検証。`python -m pyn check` も schema を通る。生成/追従確認は `python -m tools.build_schema [--check]`。

### <a id="t-11"></a>投影B へのパッチ適用 API

<sub>`task` `t-11`</sub>

- `depends`: `t-03`
- `est`: `1.5h`
- `status`: `done`

s-01 の実運用部分。AI が投影B に差分を当て、正準形へ戻す経路を関数として提供する(例: set_attr(id, key, value) / move(id, new_parent))。

#### <a id="t-11.result"></a>結果

<sub>`result` `t-11.result`</sub>

pyn/patch.py + `python -m pyn patch`。ID 宛の操作を正準形に当て、射影を再生成する純粋関数群(set_attr / del_attr / set_title / set_prose / add_prose / add / remove / move / rename)と、宣言的な op リストを受ける apply()。全か無かで適用し、失敗時は文書を変更しない。

### <a id="t-12"></a>散文Markdown方言の仕様書化

<sub>`task` `t-12`</sub>

- `depends`: `t-06`
- `est`: `0.5h`
- `status`: `done`

q-03 の決定(見出し禁止、表・コードブロック・強調は許可)は実装済みだが、仕様として明文化されていない。 なお本セッションで、見出し禁止だけは canonicalize が実際に拒否するようにした(フェンス内は対象外)。残るは文書化。

#### <a id="t-12.result"></a>結果

<sub>`result` `t-12.result`</sub>

docs/prose-dialect.pyn(正本)と docs/prose-dialect.md(Markdown射影)。仕様書自身を .pyn で書き、見出しを子ノードで表現することで方言を実演している。tests/test_prose_dialect.py が仕様書の主張を1件ずつ実装で裏づける。

### <a id="t-13"></a>Markdown 射影(.md の生成)

<sub>`task` `t-13`</sub>

- `depends`: `t-06`
- `est`: `1h`
- `status`: `done`

Handover.md だけが手書きのままで、d-00 の『二重管理を作らない』に反している。正準形から Markdown を吐く射影を足し、Handover.md も生成物にする。

#### <a id="t-13.result"></a>結果

<sub>`result` `t-13.result`</sub>

pyn/render_md.py + `python -m pyn md`。Handover.md も tools.handover_to_pyn の生成物になり、d-00 の二重管理が解消した。手書き本文は readme[] として Handover.json へ移設済み。

### <a id="t-14"></a>コメントの位置づけを実態に合わせ、消える前に警告する

<sub>`task` `t-14`</sub>

- `depends`: `t-11`, `t-13`
- `est`: `0.5h`
- `status`: `done`

d-01 は『コメントで「なぜ」を正本に残せる』と主張していたが、コメントは正準形に保存されず、射影の再生成(pyn a / b / json / patch)で黙って消えていた。主張を実態に合わせ、消える場合は警告を出す。

#### <a id="t-14.result"></a>結果

<sub>`result` `t-14.result`</sub>

pyn/parser.py の comment_lines()(散文ブロック内の # は誤検出しない)と、CLI の警告。d-01 の syntax とサンプルのコメント文面も訂正。tests/test_comments.py で検証。

### <a id="t-15"></a>AI エージェント向けの操作ガイドを置く

<sub>`task` `t-15`</sub>

- `depends`: `t-13`
- `est`: `1h`
- `status`: `done`

Codex CLI など他のエージェントがこのリポジトリを扱えるようにする。引継ぎ文書は経緯の読み物であって操作手順ではなく、patch の ops 形式が docstring にしかなかった。

#### <a id="t-15.result"></a>結果

<sub>`result` `t-15.result`</sub>

docs/agents.pyn(正本)→ AGENTS.md(生成物)。守るべき規律・正本と生成物の対応・コマンド・patch の ops 一覧・.pyn を書くときの制約・検証手順を1枚にまとめた。生成は tools/build_docs.py が担い(docs/prose-dialect.md も同じ経路へ移した)、tests/test_docs.py と CI が追従を強制する。CLAUDE.md は AGENTS.md への案内のみ。

### <a id="t-16"></a>正本を Handover.json から Handover.pyn へ反転する

<sub>`task` `t-16`</sub>

- `depends`: `t-11`, `t-13`
- `est`: `2h`
- `status`: `done`

Handover.json は PYN の正準形ではなく独自形だったため、PYN へ写す変換器(293行)を人間が保守していた。`.pyn ⇄ 正準形` は可逆なので、正本を最初から `.pyn` にすれば変換器は不要になる。

移行の設計判断は案A —— JSON のキーが持っていた意味(`conclusion` / `problem` / `rationale` …)を、散文の太字ラベルではなく**型付きの子ノード**にする。太字ラベルにすると [止揚2: インラインを『装飾』ではなくグラフの辺にする](#s-02) が否定した「意味を表記に埋める」形に戻ってしまうため。

#### <a id="t-16.result"></a>結果

<sub>`result` `t-16.result`</sub>

`Handover.pyn` が正本になり、`Handover.json` は削除。`tools/handover_to_pyn.py` は 293 行の変換器から、射影を吐くだけの 95 行へ縮小した(変換対応表がまるごと消えた)。意味は `conclusion` / `rationale` / `result` / `criteria` などの型付きノードとして構造に残っている。

副作用として、この文書の更新自体が `pyn patch` で行えるようになった(この t-16 ノードもパッチで追加している)。

### <a id="t-17"></a>ID 規律を機械で支える(採番 + 消失検出)

<sub>`task` `t-17`</sub>

- `depends`: `t-16`
- `est`: `2h`
- `status`: `done`

[全ノードに一意なIDを振る規律が必須](#cost-1) の mitigation に「ID自動採番で緩和する」と書いてあった項目。ただし規律の本体は「振ること」ではなく **「振った ID を変えないこと」** なので、採番と消失検出の二段構えにした。

専用エディタ案は撤回した。必要なのは UI ではなく採番規則と検出であり、エディタを自作するのは「自作はフォーマッタ1本+ハイライタ50行だけ」という [止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) の約束を自分から破ることになるため。

#### <a id="t-17.result"></a>結果

<sub>`result` `t-17.result`</sub>

`python -m pyn id` — ID の無い `type "title":` 宣言に「親の ID + 連番」で採番する。テキストのまま処理するのでコメント・空行・並びが保たれ、既存の ID には触れない。冪等。

`python -m tools.check_ids` — 一度振った ID が消えていないかを git と比べて検出する。意図的な廃止は `retired-ids.txt` に理由付きで記録すれば通る。CI にも入れた。

タイトルからスラッグを作る方式は日本語で破綻するため採用していない(「認可エンドポイント」から使える ID は作れない)。親 ID を接頭辞にすると命名の階層が残り、`pyn/repair.py` の修復候補ヒューリスティクスも生きる。

実装中に、番号の空きを埋める実装と「単調増加」と書いた docstring が食い違っていたので、削除された ID が別の意味で復活しないよう単調増加のほうに揃えた。

### <a id="t-18"></a>効かないフラグを黙って無視しない(patch --dry-run を実装する)

<sub>`task` `t-18`</sub>

- `depends`: `t-11`, `t-14`
- `est`: `1h`
- `status`: `done`

`--dry-run` は `id` でしか読まれていなかったが、argparse はどのアクションに付けても受け取るので、`patch --dry-run` は**黙って無視されて入力を上書き**していた。外部の利用者が実際に踏んで報告してきた。試運転のつもりの 1 回が本適用になる。

これは [コメントの位置づけを実態に合わせ、消える前に警告する](#t-14) と同じ罪である。あそこで「コメントは黙って消さない」と決めたのと同じ理由で、読まないフラグも黙って捨ててはいけない。特に patch は既定で入力を上書きするので、**防いだつもりが防げていない**という最悪の形になる。

#### <a id="t-18.result"></a>結果

<sub>`result` `t-18.result`</sub>

`patch --dry-run` を実装した。当ててみて、参照解決まで確かめて、何も書かずに終わる。当たらないパッチは dry-run でも失敗する(そのための試運転なので)。結果を見たいときは `--dry-run` を外して `-o` で別ファイルへ出せばよく、原本を触らない経路は元からあった。

結果を標準出力へ流す案は取り下げた。cp932 コンソールでは文書中の `—` などで `UnicodeEncodeError` になり、**安全なはずのフラグが新しいクラッシュ経路になる**ため。`id --dry-run` と同じく要約だけを出す。

あわせて、アクションごとに読むフラグの表(`ACCEPTED_FLAGS`)を置き、**読まないフラグを渡されたら終了コード 2 で断る**ようにした。`check --dry-run` も `html --ops` も、もう黙って無視されない。今回の事故は「無視」が一箇所あっただけでは済まず、同じ形の穴が`--ops` `--as` `--title` にも空いていた。

テスト実行時の副次的な発見として、CLI を subprocess で起動するテストがこの環境(Windows / Python 3.14)で 8 件落ちていた。子プロセスのパイプ出力がロケール既定(cp932)になるため、日本語のメッセージを UTF-8 として復号した時点で `UnicodeDecodeError` となり、`proc.stdout` が None で返っていた。`conftest.py` で `PYTHONIOENCODING=utf-8` を既定にして解消した(`AGENTS.md` が利用者に案内している回避策と同じもの)。

### <a id="t-19"></a>出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)

<sub>`task` `t-19`</sub>

- `depends`: `t-18`
- `est`: `0.5h`
- `status`: `done`

外部プロジェクトでの実運用で、[効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18) のあとに残っていた 2 件。

- `pyn a` / `md` などを標準出力へ流すと、Windows でパイプやリダイレクトを受けたときにロケール既定(cp932)となり、`⇄` や `—` で `UnicodeEncodeError` になっていた。エージェントは出力を必ずパイプで受けるので、「たまに化ける」ではなく**確実に落ちる**。[効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18) は dry-run で標準出力を使わないことで避けただけだった
- 投影A は空行を持たないため、手書きの `.pyn` に patch を当てるたびに節と節のあいだの空行がすべて詰まっていた。2 行の追記に 7 箇所の空行削除が混ざり、本当の変更が埋もれる。コメント([コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02))と違い、警告も出ていなかった

#### <a id="t-19.result"></a>結果

<sub>`result` `t-19.result`</sub>

CLI は標準出力・標準エラーを**常に UTF-8 で書く**(`pyn/cli.py` の `use_utf8_stdio`)。ファイル出力と同じ扱いで、`pyn a doc.pyn > out.pyn` もそのまま読み戻せる。`PYTHONIOENCODING` の案内は不要になり、[効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18) で `conftest.py` に入れた回避策も外した(残すと、この保証が壊れてもテストが気づけない)。

投影A は**子ノードの前に空行を置く**(宣言の直後に来る最初の子だけは詰める)。人が書く形と同じなので、patch の差分は変えた行だけになる。正準形は変えていないので往復([正準化の仕様と往復テストが必須](#cost-2))には触れない。この変更の適用で、`Handover.pyn` 自身にも一度だけ空行が増えた。

コメントは引き続き保存しない([コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02))。テスト 694 件(+7)。いずれも修正前のコードで落ちることを確かめてある。

### <a id="t-20"></a>pip で入れられるようにする(pyproject.toml)

<sub>`task` `t-20`</sub>

- `depends`: `t-19`
- `est`: `1h`
- `status`: `done`

[pip で入れられるようにする(pyproject.toml)](#backlog.packaging) の実施。`.pyn` は「sed で直さず `pyn patch` で書き換える」形式なので、ツールが手元に無いことは、そのまま形式が使えないことになる。外部プロジェクトで使うたびに、このリポジトリを clone してそこを cwd にする必要があった。

#### <a id="t-20.result"></a>結果

<sub>`result` `t-20.result`</sub>

`pyproject.toml` を足し、`pip install git+https://github.com/dataclock-jp/pyn.git` で入るようにした。`pyn` コマンド(`pyn.cli:main`)が使える。配布するのは `pyn/` だけで、`tools/` と `tests/` は含めない。依存は無し、`requires-python` は 3.11 以上、バージョンは `pyn.__version__`(1.1.0)を唯一の源にした。PyPI には出していない。

インストールした環境では `pyn check` が落ちるところだった。`load_schema()` がリポジトリ直下の `schema/canonical.schema.json` を読んでいたためである。ファイルを読むのをやめ、`build_schema()` から作るようにした。ファイルはもともとその生成物で、両者がバイト単位で一致することは `tests/test_schema.py` が強制しているので、検証の結果は変わらない([canonicalize の検証を JSON Schema と接続する](#t-10) の「配布物にも通す」はそのまま成り立つ)。

テストはリポジトリの中で動くので、この種の取りこぼしには気づけない。CI に install ジョブを足し、Ubuntu と Windows で `pip install .` してから**リポジトリの外で** `pyn check` などを動かすようにした。テストも 3.11 と 3.14 の両方で回す。

ほかに見つけたもの: description に `—` を入れていたら、Windows で `pip show pyn` が pip 自身の `UnicodeEncodeError` を出した([出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19) と同じ種類の問題)。`PYN:` に変えた。また setuptools はビルド時に `build/` を作業場所に使うが、このリポジトリの `build/` は生成物をコミットしている場所なので、`build/lib/` などだけを `.gitignore` で除外した。

テスト 702 件(+6)。

### <a id="t-21"></a>CLI の書き出しを OS によらず LF にする

<sub>`task` `t-21`</sub>

- `depends`: `t-20`
- `est`: `0.5h`
- `status`: `done`

`Path.write_text` の既定はテキストモードなので、Windows では `-o` / `patch` / `id` の書き出しも標準出力も改行が CRLF になっていた。このリポジトリの `.gitattributes` は「生成物をバイトで比較するテストがあるので LF に統一する」としており、git が LF に揃えるので実害は出ていなかったが、コミットのたびに「CRLF will be replaced by LF」の警告が出ていた。そういう設定の無いリポジトリで pyn を使うと、触っていない行まで差分になる。

#### <a id="t-21.result"></a>結果

<sub>`result` `t-21.result`</sub>

CLI のファイル書き出しを `write_text()`(UTF-8・`newline="\n"`)に集め、標準出力・標準エラーも `use_utf8_stdio()` で改行を変換しないようにした。`pyn a doc.pyn > out.pyn` は `-o` と同じバイト列になる。CRLF の入力を patch / id で書き直すと LF に揃う。リポジトリ保守用の `tools/`(handover_to_pyn / build_docs / build_schema)も同じく LF で書く。

テストは書き出したファイルと標準出力のバイト列に `\r` が無いことを見る(Linux では元から通るので、Windows で修正前に落ちることを確かめた)。CI の install ジョブでも、Windows で `pyn a … -o` の結果に `\r` が無いことを確かめる。バージョンは 1.1.1。テスト 709 件(+7)。

### <a id="t-22"></a>tools/ のメッセージも UTF-8 で出す

<sub>`task` `t-22`</sub>

- `depends`: `t-19`, `t-21`
- `est`: `0.5h`
- `status`: `done`

[tools/ のメッセージも UTF-8 で出す](#backlog.tools-stdio) の実施。`tools/` の 4 本は pyn の CLI を通らないので、[出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19) の「標準出力は常に UTF-8」が届いていなかった。Windows でパイプを受けると `OK  生成物は追従しています` のような日本語のメッセージが cp932 で出て、UTF-8 として読む側(エージェント・CI のログ)では化けていた。第7セッションの再開時に、状態確認の出力で実際に化けているのを見て着手した。

#### <a id="t-22.result"></a>結果

<sub>`result` `t-22.result`</sub>

handover_to_pyn / build_docs / build_schema / check_ids の `main()` の先頭で `pyn.cli.use_utf8_stdio()` を呼ぶようにした。標準出力・標準エラーは CLI と同じく UTF-8・LF になる。

テストは `tests/test_tools.py`。[出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19) と同じく `PYTHONIOENCODING=cp932` でパイプの状況をどの OS でも再現し、各ツールの出力が UTF-8 として読めて CR を含まないことを見る。修正前に 4 件とも落ちることを確かめた。tools/ は配布物に含まれないのでバージョンは上げていない。

### <a id="t-23"></a>docs/*.pyn の先頭コメントを生成物側の注記に移す

<sub>`task` `t-23`</sub>

- `depends`: `t-15`
- `est`: `0.5h`
- `status`: `done`

[docs/*.pyn の先頭コメントを、patch のたびに手で戻さずに済むようにする](#backlog.doc-comments) の実施。`docs/agents.pyn` と `docs/readme.pyn` の 1 行目の `#` コメント(「この文書の正本。… 手で編集しない」)は、[コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02) のとおり patch のたびに消え、第6セッションだけで 4 回手で戻していた。

「手で編集しない」を読む必要があるのは、正本ではなく生成物を開いた人である。正本の側にデータとして移す(`note:` 属性や散文)と、AGENTS.md や README.md の本文にその一文が出てしまう。Handover.md は `tools/handover_to_pyn` が生成物の先頭に注記を出しており、同じ形にそろえるのが筋だった。

#### <a id="t-23.result"></a>結果

<sub>`result` `t-23.result`</sub>

`tools/build_docs` が、生成する `.md`(AGENTS.md / README.md / docs/prose-dialect.md)の先頭に「このファイルは docs/….pyn から生成されています(手で編集しないこと)」を出す。正本の `#` コメントは、空の ops を patch で当てて消した(テキストは手で書き換えていない)。

`tests/test_docs.py` に 2 種類足した: 生成物が出どころを名乗っていること、`docs/*.pyn` に `#` コメントが無いこと。後者は、patch で消えるものを正本に置き直さないための見張りである。`actions` から「当てたあとに戻す」の項目を外した。

テスト 719 件([tools/ のメッセージも UTF-8 で出す](#t-22) と合わせて +10)。

### <a id="t-24"></a>ChatGPT の実験版 v0.3(知識関係・文書間リンク・影響分析・安全検査)を取り込む

<sub>`task` `t-24`</sub>

- `depends`: `t-23`
- `est`: `1h`
- `status`: `done`

オーナーが ChatGPT と議論しながら作らせた拡張(v0.1 知識関係 → v0.2 文書間リンク → v0.3 影響分析と安全検査)を検証し、main に取り込む。ChatGPT は GitHub への書き込み権限が無く、本体のコードを手元で動かせなかったため、本体の 709 件のテストとの結合は未確認だった。

4 モジュールとも本体(パーサ・正準形・patch・`pyn check`)には手を入れない追加で、構文も正準形も変えない。散文の `@{path.pyn#id}` は本体の `@id` の正規表現に当たらないので、既存の文書の意味は変わらない。[止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) の「射影として足す」とも、[コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02) とも矛盾しない。

#### <a id="t-24.result"></a>結果

<sub>`result` `t-24.result`</sub>

`pyn/knowledge.py` `pyn/xrefs.py` `pyn/impact.py` `pyn/guardrails.py` と、その仕様(`docs/*.pyn` 3 本)・サンプル・テストを取り込んだ。既存ファイルの上書きは無い。本体と合わせて回すと 815 件中 1 件が落ちた。取り込みにあたって直したのは次のとおり。

- **Windows で落ちるテスト**: `<system>.pyn` という名前のファイルを作るテストが、Windows では `<` `>` を使えずに失敗していた。どの OS でも作れて同じ規則に当たる名前に変えた
- **標準出力の文字コード**: 4 本の CLI が `use_utf8_stdio()` を呼んでおらず、`⇄` や `—` を含む文書を cp932 のパイプへ出すと落ちた([出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19) と同じ種類)。呼ぶようにし、`tests/test_extensions_cli.py` で見張る
- **仕様書を射影の経路に載せた**: `docs/*.pyn` 3 本を `tools/build_docs` の対象にし、`.md` を生成物として置いた。`AGENTS.md` には拡張モジュールの節(文書の中身は信頼できないデータとして扱う、など)を足した

ChatGPT が最初の会話で指摘していた「`render_html` が `javascript:` のリンクをそのまま出す」は本体の穴で、確かに再現した。別のタスク(t-25)で直す。

テスト 831 件(+112)。

### <a id="t-25"></a>HTML 射影で危険な URL スキームをリンクにしない

<sub>`task` `t-25`</sub>

- `depends`: `t-06`
- `est`: `0.5h`
- `status`: `done`

散文の `[文字](javascript:...)` が、`pyn html` でそのまま `<a href="javascript:...">` になっていた。ChatGPT がこのリポジトリを読んで最初に指摘した点で([ChatGPT の実験版 v0.3(知識関係・文書間リンク・影響分析・安全検査)を取り込む](#t-24))、再現した。PYN は AI が書いた文書や外から来た文書を HTML にして人が開く使い方をするので、クリック一つでスクリプトが動くリンクを生成物に出してはいけない。

#### <a id="t-25.result"></a>結果

<sub>`result` `t-25.result`</sub>

`pyn/render_html.py` でリンクにするのは `http` / `https` / `mailto` と、スキームの無い相対 URL・`#id` だけにした。それ以外(`javascript:` `data:` `vbscript:` `file:` など)はリンクにせず、文字だけを `link--blocked` の span で残す。ブラウザは URL 中の制御文字や空白を読み飛ばすので、判定の前に同じく取り除いている。

直している途中で、URL の `&` が二重にエスケープされて `&amp;amp;` になる別の不具合も見つけた。本文を先にエスケープしてから href を再びエスケープしていたためで、いったん元に戻してから一度だけエスケープするようにした。

Markdown 射影は従来どおり素通し(表示の安全はビューア側の責任)。テストは `tests/test_render_html_links.py`。修正前に 7 件落ちることを確かめた。テスト 843 件(+12)。

### <a id="t-26"></a>知識の取り込み審査(pyn.intake)— 記憶する前に評価し、承認されたものだけを反映する

<sub>`task` `t-26`</sub>

- `depends`: `t-24`, `t-25`
- `est`: `3h`
- `status`: `done`

ChatGPT が v0.3 の最後に「次の段階で最も重要」と挙げたもの。AI が新しい知識を記憶する前に、出典・信頼性・既存知識との矛盾を評価し、承認された内容だけを知識体系へ反映する。これで記憶の蓄積から、検証を伴う知識の発展へ進める。設計判断は [知識は記憶する前に審査し、承認されたものだけを反映する](#d-03)。

#### <a id="t-26.result"></a>結果

<sub>`result` `t-26.result`</sub>

`pyn/intake.py` に `evaluate`(評価だけ。何も書き換えない)→ `approve`(人が承認記録を作る)→ `admit`(承認記録が今の状態と一致すれば反映)の 3 段を実装した。判定は `reject` / `review` / `approvable` の 3 つで、CLI の終了コードは 4 / 3 / 0。所見の一覧と意味は `docs/knowledge-intake.md`(正本 `docs/knowledge-intake.pyn`)。

- **出典**: 主張は `cites` で `source` ノード(出典台帳)を指す。出典の無い主張と`blocked` の出典は却下、信頼性が `min_reliability` 未満なら review、`confidence` が出典の信頼性を超えたら review
- **矛盾**: `subject` / `predicate` / `value` が同じ主語・述語で値の違う既存の主張と(有効期間が重なるときだけ)、提案の中どうしでも突き合わせる。既存知識への `contradicts` / `supersedes` と、もう有効でない知識への依拠も review
- **安全**: 候補のタイトル・散文・属性を `pyn.guardrails` に通し、当たれば却下。CLI は提案ファイルを読む前に検査する。`policy` / `intake` / `proposal` 型は提案から足せない
- **承認と反映**: 承認記録は提案と知識体系の SHA-256 を持ち、`admit` は直前に評価し直して一致しなければ断る。反映すると、足したノードに `admitted_via` を、`policy` の `ledger` の下に`intake` ノード(承認者・時刻・所見・提案の散文)を残す

あわせて `pyn.knowledge` が `cites` と `source` の `reliability` を検証するようにし、`pyn.impact` は `cites` も依存として追う(出典の信頼性が変われば、引用した主張が再検討の候補に上がる)。ChatGPT 版のサンプル `agent-memory.pyn` も `cites` に移した。サンプルは `samples/intake/`(知識体系 1 本と、approvable / review になる提案 2 本)。

バージョンは 1.2.0。CI の install ジョブで、入れた環境から `pyn.intake` が動くことも確かめる。テスト 886 件(+43)。

### <a id="t-27"></a>複数文書の検索(pyn.query)— 検索語を含む文を、一つの PYN 文書として射影する

<sub>`task` `t-27`</sub>

- `depends`: `t-24`, `t-25`
- `est`: `2h`
- `status`: `done`

オーナーの発案。検索語やキーワードを引数にして、それを含む文を複数の文書から射影する。人が読むなら HTML、AI が読むなら `.pyn` のまま、という使い分けで、人からの検索と AI からの検索を区別できるようにする。将来はノードと辺を表に落としてリレーショナル DB(SQLite)にする案もあり、今回はその段階 1(DB なしの検索射影)。設計判断は [検索結果も PYN 文書として返し、人と AI で射影と保護の既定値を変える](#d-04)。

#### <a id="t-27.result"></a>結果

<sub>`result` `t-27.result`</sub>

`pyn/query.py` に `find` を実装した。`python -m pyn.query find 検索語... --in PATH...`。終了コードは grep と同じ(0 = 見つかった / 1 = 見つからなかった / 2 = 指定の誤り)。仕様は `docs/query.md`(正本 `docs/query.pyn`)。

- **照合**: タイトル・属性・散文をまとめてノード単位で照合する(既定はすべての語、`--any` でいずれか)。NFKC と大文字小文字を吸収する。`--type` で型を絞れる
- **抜き出し**: 折り返された行をつないでから文に分ける。箇条書きの記号は残し、コードフェンスの中の行は同じフェンスで包み直す。`--unit block` なら散文ブロックごと
- **結果の文書**: `query` → `file` → `hit` の木。`hit` は `at`(元の文書と ID)・`node_type`・`within`・`matched_in` を持つ。抜き出した文の中の参照は文書間参照 `@{path#id}` に書き換えるので、結果は `pyn check` を通る
- **使い手**: `--for ai`(既定)は `.pyn` で、安全検査に当たったノードの本文とタイトルを伏せる(`withheld`)。`--for human` は HTML で、検索語を強調し、上位ノードをタイトルで並べ、当たったノードは警告付きで見せる
- **安全検査**: `pyn.guardrails.safe_read` に `screen=False` を足し(既定は不変)、内容の検査をノード単位に移した。この引継ぎ文書は攻撃例の字面を含むのでファイルごと隔離されるが、検索はできる

作業中、置換スクリプトの文字列を raw にし忘れて、`\n` が本物の改行になる事故がまた起きた([次にやること](#actions) の注意どおり)。壊れた 2 行はエディタで直し、テストの修正は Edit ツールで行った。

バージョンは 1.3.0。CI の install ジョブで、入れた環境から検索して結果が `pyn check` を通ることも確かめる。テスト 927 件(+41)。

### <a id="t-28"></a>検索の段階 2: 正準形を SQLite へ射影する(pyn.db)

<sub>`task` `t-28`</sub>

- `depends`: `t-27`
- `est`: `2h`
- `status`: `done`

[検索の段階 2: 正準形を SQLite へ射影する](#backlog.query-sqlite) を実装する。ノード・属性・散文・辺を表に落とし、SQL で JOIN や再帰 CTE を書けるようにする。FTS5 の trigram で全文索引を張り、段階 1 の検索([複数文書の検索(pyn.query)— 検索語を含む文を、一つの PYN 文書として射影する](#t-27))も DB から引けるようにする。設計判断は [SQLite への射影も生成物にとどめ、往復で射影であることを保証する](#d-05)。

#### <a id="t-28.result"></a>結果

<sub>`result` `t-28.result`</sub>

`pyn/db.py` に `build` / `sql` / `restore` / `verify` を実装した(`python -m pyn.db`)。仕様は `docs/db.md`(正本 `docs/db.pyn`)。

- **表**: `docs` `nodes` `attrs` `prose` `edges` `node_text`(+ FTS5 の `node_fts`)`skipped` `meta`。パスは root からの相対
- **辺**: 散文の参照(`ref`)、文書間参照(`xref`。root からの相対に直す)、値が同じ文書の ID と一致する属性(キー名が `kind`)、`pyn.knowledge` の relation ノード(relation の `kind`)
- **往復**: 往復テストと同じ乱数木 60 本と、このリポジトリの文書すべてで `restore(build(x)) == x`。空の配列・真偽値と整数・1.0 と 1・64 ビットを超える整数も区別して戻す
- **読むだけの SQL**: 読み取り専用で開き、authorizer で読み取り以外を拒否する。文は 1 つ、5 秒・1000 行まで。結果は PYN 文書(`sql` → `row`)で、AI 向けでは安全検査に当たったセルを伏せる。人向けは HTML の表
- **検索**: `pyn.query find --db` は全文索引で候補を絞ってから段階 1 と同じ照合をかける。結果は文書から検索したときと同じ(テストで確認)。3 文字以上の語は trigram の索引で、2 文字以下は全件走査。FTS5 の無い SQLite でも同じ結果になる
- **作り直しの安全**: 出力先が `pyn.db` の DB でなければ上書きしない(`--force`)。一時ファイルに書いてから置き換える

FTS5 は MATCH のときに内部で `PRAGMA data_version` を読むので、authorizer でこれだけは通した(値を与える形は拒否)。仕様書の問い合わせの例は、テストがリポジトリの DB に流して確かめる。

バージョンは 1.4.0。CI の install ジョブで、入れた環境から DB を作り、SQL を流し、`verify` することも確かめる。テスト 972 件(+45)。

### <a id="t-29"></a>check が、次の patch で入る整形を先に知らせる

<sub>`task` `t-29`</sub>

- `depends`: `t-19`
- `est`: `0.5h`
- `status`: `done`

[手書きの .pyn に初めて patch を当てたときの差分を予告する](#backlog.first-patch-diff) の実施。手で書かれてきた `.pyn` に初めて patch を当てると、正準化で属性がキー順に並び、子ノードの前に空行が入る([出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19))。外部プロジェクトでは、中身の変更 2 行に対して差分が 114 行になった。仕様どおりだが、patch を当てるまで誰も知らない。[コメントの位置づけを実態に合わせ、消える前に警告する](#t-14) / [効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18) と同じく、書き換えの前にその場で言う。

#### <a id="t-29.result"></a>結果

<sub>`result` `t-29.result`</sub>

`pyn check` は検証が通ったあと、入力が「patch が書き戻す形」と違えば標準エラーに知らせを出す。何行ちがうか、`#` コメントがあればそれが消えること([コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02))、整形だけを先に済ませるコマンド(`pyn a doc.pyn -o doc.pyn`)の 3 つ。比べる相手は入力と同じ射影(投影A / 投影B / JSON)で、patch が選ぶものと同じ。

**検証の結果は変えない。** 終了コードは 0 のまま、標準出力の `OK` の行もそのまま。整形されていないことは誤りではないので、CI を落とす理由にしない。正準形で書かれた文書では何も出ない(このリポジトリの正本はすべてそうで、テストが見張る)。

パスに空白があるときは、知らせの中のコマンドを引用符で囲む(このリポジトリ自身のパスに空白があり、そのまま貼ると動かなかった)。

バージョンは 1.4.1。正準形の整形は変えていない。テストは `tests/test_check_format.py`。テスト 984 件(+12)。

### <a id="t-30"></a>通読で見つけた欠陥とセキュリティの穴を直す

<sub>`task` `t-30`</sub>

- `depends`: `t-29`
- `est`: `3h`
- `status`: `done`

オーナーの依頼。リポジトリを通読し、境界の入力を実際に流して確かめた。見つかったのは、どれも「テストは通っていたが、境界の入力で壊れる」種類のものである。明確な欠陥とセキュリティの穴は直し、仕様の判断が要るものは [着手候補](#backlog) に残した。

#### <a id="t-30.result"></a>結果

<sub>`result` `t-30.result`</sub>

**往復が成り立たない入力(本体)**

- 属性値の CR を生で書いていたので、patch や JSON から CR の入った値が来ると、書き戻したファイルが読めなくなった(原本が壊れる)。`\r` と書くようにした
- 小数を桁数を決め打ちで書いていたので、`1e-11` が `0.0` になった。桁を落とさずに展開する
- NaN / Infinity は `nan` / `inf` と書かれ、読み戻すと文字列になった。`canonicalize` が断る
- ID・型・属性キーの検査が、改行で終わる文字列を通していた(Python の `$` は末尾の改行の手前にも合う)。宣言行が割れて読めなくなる。全体一致で見る
- 散文の中の単独の CR が、読み戻すと改行に変わっていた。正準化で改行にそろえる

**CLI**

- 無いファイル・壊れた JSON・UTF-8 でないファイルで、トレースバックになっていた。1 行で言う
- patch は、書き戻す文面を読み直して同じ文書に戻ることを確かめてから書く(整形に不具合があっても原本を壊さない、最後の砦)
- `doc.json --as a` を `-o` なしで当てると、`.json` に `.pyn` の文面が入っていた。拡張子と食い違う射影は書かない

**セキュリティ**

- **検索**: ファイル名に書いた命令文が、「読めなかった文書」の一覧を通って AI 向けの結果に出ていた。AI 向けでは、検査に当たるパスを伏せる。DB に記録されたパスも同じ
- **検索**: 抜き出しは折り返しをつないで渡すのに、検査は元の形にしかかけていなかった。行をまたいだ手口が、つながった形で AI に渡っていた。載せる抜き出しも検査する
- **取り込み審査**: 提案の中の `source` の自己申告(`reliability` / `status`)が、反映で台帳にそのまま入っていた。次の提案がその出典を引くと、審査なしで通る。反映では `unverified` として載せる([知識は記憶する前に審査し、承認されたものだけを反映する](#d-03) の「自己申告させない」を、反映の側でも守る)
- **取り込み審査**: 出典を求めない型の下に置いた主張が、出典なしで通っていた。入れ子のノードは、祖先の `cites` に従う
- **安全検査**: 所見ごとに改行を数え直していて、制御文字の多い入力で検査が止まった(16 万文字で 4.7 秒、2 MB なら数分)。改行の位置を一度だけ索引にする
- **安全検査**: リンク越しに開いた作業場所(macOS の `/tmp`、ジャンクション)が、まるごと検疫されていた。root までを解決してから比べる(root の中のリンクは今までどおり断る)
- **DB**: 読むだけの SQL に、値の大きさ(8 MB)と結果の大きさ(32 MB)の上限を足した。`trusted_schema` を切る。`verify` は root の外を指すパスの有無を調べない
- **HTML**: リンクの URL の中まで、あとの置換が書き換えていた(`*a*` が `<em>` に)。危険な出力にはなっていなかったが、href が壊れていた

テストは `tests/test_hardening.py`(65 件)。修正前のコードで 41 件が落ちることを、`git worktree` で HEAD を別の場所に出して確かめた。残りの 24 件は、もともと守れていたこと(HTML に動く内容が出ない、root の外は読まない)の見張りである。仕様は `docs/knowledge-intake.pyn` / `docs/query.pyn` / `docs/db.pyn` に書き足した。テスト 1049 件(+65)。

### <a id="t-31"></a>仕様の判断が要るとして残した 4 件を直す(参照の終わり / 重複属性 / rename / 行またぎ)

<sub>`task` `t-31`</sub>

- `depends`: `t-30`
- `est`: `2h`
- `status`: `done`

[通読で見つけた欠陥とセキュリティの穴を直す](#t-30) で、直すと仕様が変わるので [着手候補](#backlog) に残した 4 件。オーナーの指示で直した。判断の中身は、それぞれ次のとおり。

#### <a id="t-31.result"></a>結果

<sub>`result` `t-31.result`</sub>

**参照の終わりと URL([参照の終わりと、URL の中の `@` をどう扱うか決める](#backlog.ref-boundary))** — 参照は英数字か `_` で終わるものにした。文末に参照を書いたときのピリオドは、もう ID に含まれない。リンクの行き先と裸の URL の中の `@` は参照にしない。裸の URL は ASCII の URL 文字だけを続きと見る(日本語の文は URL の直後に空白を置かないので、空白までを URL にすると後ろの文の参照まで巻き込む)。

規則は `pyn/refs.py` の 1 か所にまとめ、抽出・HTML・Markdown・rename・検索が同じものを使う。レンダラは自前の正規表現を持っていたので、「辺として数えたもの」と「リンクとして描いたもの」が食い違いえた。エディタの文法も同じ形にし、テストが突き合わせる。

**同じ属性の 2 回書き([同じ属性を 2 回書いたとき、黙って後勝ちにしない](#backlog.dup-attr))** — 断るようにした(行番号を言う)。どちらを残すつもりだったかは書き手にしかわからないので、読む側で決めない。[コメントの位置づけを実態に合わせ、消える前に警告する](#t-14) / [効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18) と同じ考え方である。

**rename と属性の ID([rename で、属性の中の ID も張り替えるか決める](#backlog.rename-attrs))** — 既定では張り替えず、頼まれたとき(`"attrs": true`)だけ張り替える。張り替えるのは、値が古い ID とちょうど一致する文字列(配列の要素を含む)。既定を「張り替える」にしなかったのは、`status: done` と `done` という ID のように、たまたま同じ綴りの値まで黙って変わるからである。代わりに、古い ID が属性に残っていれば CLI が知らせる(`--dry-run` でも出る)。黙って残すことも、黙って変えることもしない。

**安全検査の行またぎ([安全検査の規則が、行をまたぐ書き方に当たらない](#backlog.guard-linewrap))** — 段落の中で折り返された行をつないだ形にも規則をかける。空行と散文の区切りは段落の終わりとしてつながない。位置は変えないので、行番号は元の文面のものが出る。`scan_text` を直したので、ファイル単位の検査・`pyn.intake`・`pyn.knowledge`・検索のどれにも効く。字面の検査が安全の証明でないことは変わらない。

読み方が変わるので、バージョンは **1.5.0**。進める前に、このマシンにある外の文書とこのリポジトリの文書(合わせて 45 本)で、解析の結果・参照・安全検査の所見の基準を取り、変更のあとに突き合わせた。差は 0 件(重複属性なし・参照の変化なし・新しい誤検出なし)。テストは `tests/test_backlog_t31.py`(45 件)。仕様は `docs/prose-dialect.pyn` / `docs/agents.pyn` / `docs/impact-security.pyn` に書き足した。テスト 1094 件(+45)。

### <a id="t-32"></a>物理の層 PPYN(pyn.physics)を取り込む — 関係表・整合・復元・時間の流れ

<sub>`task` `t-32`</sub>

- `depends`: `t-31`
- `est`: `3h`
- `status`: `done`

オーナーが物理の枠組み(射影等価原理、PEP)を検討する中で、Claude と作った試作を、このリポジトリに取り込める形に整えた。3つ以上を結ぶ関係、複素数の値、順序つきの合成、関係表から作る時間の流れを扱う。試作は当初 `.ppyn` という別の拡張子の形式だった。

[ChatGPT の実験版 v0.3(知識関係・文書間リンク・影響分析・安全検査)を取り込む](#t-24) と同じく、本体(パーサ・正準形・patch・`pyn check`)には手を入れない追加で、構文も正準形も変えない。PPYN の文書は、根のノードの `ppyn` 属性で見分ける。拡張子を分けなかったのは、`pyn.guardrails`・`pyn.knowledge`・`pyn.impact` が `.pyn` を前提にしていて、分けるとそれらが使えなくなるからである。[止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) の「射影として足す」とも矛盾しない。

**2.0.0 で、この層を別のリポジトリ ppyn に分けた([物理の層を別のリポジトリ ppyn に分ける / v2.0.0](#t-33) / [物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る](#d-06))。** ここに書いたファイルは、このリポジトリにはもう無い。

#### <a id="t-32.result"></a>結果

<sub>`result` `t-32.result`</sub>

`pyn/physics.py`、仕様 `docs/physics.pyn`(`tools/build_docs` の対象に追加)、サンプル 10 本(`samples/physics/`)、サンプルを作る `tools/physics_samples.py`、テスト `tests/test_physics.py`(195 件)を足した。既存のコードの変更は無い。`AGENTS.md` の拡張モジュールの節と README の文書の表に行を足し、CI に検査を足した。

取り込みにあたって、試作から変えたのは次のとおり。

- **読み込み**: `pyn.knowledge` と同じく、`pyn.guardrails` の安全検査を通してから読む。題名や式を標準出力に出すためである
- **CLI**: `use_utf8_stdio()` を呼ぶ([出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19))。そのアクションが読まないフラグは止める([効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18))。エラーは `physics: …` の形で標準エラーに出す
- **サンプルは生成物にした**([HTML vs JSON はトレードオフではなくレイヤーの違い](#d-00)): 状態と射影の行列から計算して書き出す。値を小数で書くので、追従はバイト単位ではなく、数が 1e-9 以内で一致することで確かめる。浮動小数点の末尾の桁は環境で変わりうるためである
- **標準ライブラリだけ**([止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03)): 固有値分解も自前(複素ヤコビ法)。語が数十個を超える表には向かない

取り込みのあと、同じブランチで、複数の party にまたがる射影を足した(`party: [A, B]`)。party が重ならない射影どうしだけを可換とし、重なる射影どうしは積の順序を区別する。離れたものどうしが、間をつなぐ射影を通ってだけ作用し合うことを書けるようにするためである。サンプルは `mediator.pyn`(2つの場所と、それをつなぐ射影)と `chain.pyn`(3つの場所の鎖)。

- **party を1つずつ持つ文書のふるまいは変えていない**: 書き換える前の実装と、サンプル 8 本の `check`・`words`・`gns`・`flow` の出力を突き合わせた。違いは、文言を直した `gns` の 1 行だけだった
- **語の標準形**: 可換な射影の並べ方を一つに決める必要がある。先頭に出せる射影のうち、party の名前が最も小さいものを順に取る。規則で移り合う語がちょうど1つの標準形にまとまることは、6 通りの文書で、長さ 5〜7 までのすべての語を総当たりして確かめた
- **記述の `parties`**: 並べた party の中だけに関わる射影が入る。外にもまたがる射影は入らない
- **PPYN の版は 0.2 のまま**: まだ取り込まれていない版への追加で、これまでの書き方はそのまま読める

そのあと、同じブランチで、`check` が、履歴の確率が負のときに指摘するようにした。それまでは、`history` の確率を `expect` と比べるだけで、確率が負でも、期待値と合っていれば通っていた。同時確率の検査は、もともと負の値を指摘する。

- **しきい値は、同時確率の検査と同じ(−1e-8)**: `expect` を書いていない履歴でも指摘する。期待値と合わない場合の表示は、そのまま残る
- **負の確率は、関係表が整合していないことを意味する**: 確率は ω(C† C) だからである。整合の検査は、必要な項がそろわなければ行われないので、履歴の側でも確かめる。きっかけは、整合の検査が行われない文書で、負の確率を出す履歴が、期待値と合っているために通っていたことである
- **サンプル 10 本の `check` の出力は変わらない**: 負の確率を出す履歴は、サンプルには無い

期待値は、状態と射影の行列から直接計算した値と突き合わせた。実装をわざと壊して(流れの向き・履歴の順序・係数の複素共役・party の可換・整合のしきい値・party の重なりの判定・並べ替えの順序・記述に入る射影の選び方・履歴の負の確率の判定)、対応するテストが落ちることも確かめた。

ここで行うのは数値の検証と計算で、その関係表が現実の系を表しているかは判定しない。流れを物理的な時間とみなすのは仮説である。オーナーの判断で、バージョンを **1.6.0** に上げた(新しい層を足した版で、本体の読み方は変えていない)。ブランチ `physics-layer` の PR(PR #1)をスカッシュマージして、main に取り込んだ(`e3c6b0b`。タグは `v1.6.0`)。テスト 1293 件(+199)。

### <a id="t-33"></a>物理の層を別のリポジトリ ppyn に分ける / v2.0.0

<sub>`task` `t-33`</sub>

- `depends`: `t-32`
- `status`: `done`

オーナーから「pyn と、物理の層を足した ppyn とを、別のリポジトリに分けるべきか」という問いがあった。分けるほうがよいと答えると、オーナーが方針を出した。pyn は標準ライブラリだけの約束を守って物理の層を取り除き、ppyn は pyn を元にして物理の層を加え、標準ライブラリにこだわらない([物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る](#d-06))。

#### <a id="t-33.result"></a>結果

<sub>`result` `t-33.result`</sub>

**pyn の側**

- `pyn/physics.py`・`tests/test_physics.py`・`tools/physics_samples.py`・`samples/physics/`・`docs/physics.pyn`(と `.md`)を取り除いた。`tools/build_docs` の対象と、CI の検査(`pyn check docs/physics.pyn`・`pyn.physics check`・`physics_samples --check`、install ジョブの 2 行)からも外した
- **公開 API を固定した**: `tests/test_public_api.py` を足した。`pyn.__all__` の名前すべてと、`pyn.guardrails` の `MAX_BYTES`・`SecurityError`・`inspect_bytes`・`safe_read`、`pyn.cli` の `use_utf8_stdio` を固定する。`AGENTS.md` に節を足した(`ag-api`)
- `AGENTS.md` と `README.md` から物理の層の記述を外し、分けたことを書いた
- 版を **2.0.0** にした([物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る](#d-06) の見送った案の 4 つ目)
- 取り除いた `.pyn` の ID は、廃止ではなく ppyn に移ったので、`retired-ids.txt` には書いていない。`tools/check_ids` は、削除したファイルを警告だけで通す
- テストは 1099 件(物理の層の 195 件と、`test_docs.py` のうち物理の仕様の分の 4 件が減り、公開 API の 5 件が増えた)

**ppyn の側**(https://github.com/dataclock-jp/ppyn)

- このリポジトリの `f5c375f` の中身を写した。パッケージは `ppyn`、中身は `ppyn.physics` で、関数の名前は変えていない。コマンドは `python -m ppyn`(`ppyn` コマンドも同じ)
- 相対 import をやめ、pyn の公開 API だけを使う。pyn には、`pyproject.toml` で GitHub のタグ `v2.0.0` に固定して依存する(pyn は PyPI に無いため)
- 計算は変えていない。テストは 205 件(写した 195 件、公開 API だけを使っていることの 1 件、文書の追従の 9 件)
- 引継ぎ文書を ppyn の側にも置いた。固有値分解を numpy にすることと、表に無い項を補う検査を取り込むことは、ppyn のタスクとして残した

## <a id="questions"></a>未解決の問い

<sub>`questions` `questions`</sub>

### <a id="q-01"></a>実装言語は? (Python / TypeScript)

<sub>`question` `q-01`</sub>

- `default_if_no_answer`: `Python`
- `status`: `resolved`

#### <a id="q-01.context"></a>背景

<sub>`context` `q-01.context`</sub>

Python: 構文が思想と一致し、テキスト処理が楽。TypeScript: HTMLレンダラとVS Code拡張が同居できる。

#### <a id="q-01.recommendation"></a>推奨

<sub>`recommendation` `q-01.recommendation`</sub>

Pythonでコア(パーサ/フォーマッタ/検証)を作り、HTMLもPython側で文字列生成。VS Code拡張が必要になった段階でTSを足す。

#### <a id="q-01.resolution"></a>決定

<sub>`resolution` `q-01.resolution`</sub>

Python。実装済み(Python 3.14 / 標準ライブラリのみ、外部依存ゼロ)。

### <a id="q-02"></a>形式名を PYN、拡張子を .pyn で確定してよいか

<sub>`question` `q-02`</sub>

- `status`: `resolved`

#### <a id="q-02.context"></a>背景

<sub>`context` `q-02.context`</sub>

会話中は仮称。.pyd はPython拡張DLLと衝突するため回避済み。

#### <a id="q-02.recommendation"></a>推奨

<sub>`recommendation` `q-02.recommendation`</sub>

確定してよい。

#### <a id="q-02.resolution"></a>決定

<sub>`resolution` `q-02.resolution`</sub>

確定。形式名は PYN、拡張子は .pyn。2026-08-26 にオーナー判断で決定した。以後この名前を仮称として扱わない。

### <a id="q-03"></a>散文ブロック内のMarkdown方言をどこまで許すか

<sub>`question` `q-03`</sub>

- `status`: `resolved`

#### <a id="q-03.context"></a>背景

<sub>`context` `q-03.context`</sub>

s-02 で『純装飾は素通し』と決めたが、表・コードブロック・見出しの扱いが未定。見出し(#)はノード構造と競合しうる。

#### <a id="q-03.recommendation"></a>推奨

<sub>`recommendation` `q-03.recommendation`</sub>

見出しは散文内で禁止(ノード型で表現すべき)。表・コードブロック・強調は許可。

#### <a id="q-03.resolution"></a>決定

<sub>`resolution` `q-03.resolution`</sub>

見出し(#)は散文内で禁止。表・コードブロック・強調・引用・箇条書き・リンクは許可。実装済み、明文化は t-12。

## <a id="actions"></a>次にやること

<sub>`actions` `actions`</sub>

- `AGENTS.md` を読む(エージェントの入口。正本は `docs/agents.pyn`)
- `python -m pytest tests -q` が 1099 passed になることを確認する
- この文書を書き換えるときは `python -m pyn patch Handover.pyn --ops ops.json`
  (ops はシェルの文字列ではなく **ファイル** で渡すこと。バッククォートが展開されて本文が壊れる)
- 手で書かれてきた `.pyn` に patch を当てる前に `pyn check` を見る。「正準形の書き方と N 行ちがいます」と出たら、整形だけを先に済ませて別のコミットにする([check が、次の patch で入る整形を先に知らせる](#t-29))
- ID を書かずに下書きしてよい。`python -m pyn id` が採番する(ただし一度振った ID は変えない)
- 正本を直したら `python -m tools.handover_to_pyn` / `build_schema` / `build_docs` で生成物を作り直す
- pyn を直して外部で使うときは、push してから `pip install --user --upgrade --force-reinstall "git+https://github.com/dataclock-jp/pyn.git"` で入れ直す
- 修正前のコードでテストが落ちるかを確かめるとき、`git stash` は使わない(戻したあとに修正が消えたことがある。PROGRESS.md の t-19)。`git worktree add` で HEAD を別の場所に出して回す
- バックスラッシュを含む置換は、シェルにも置換スクリプトの文字列リテラルにも通さない。エディタの置換機能(Claude Code なら Edit ツール)で行う。事故の経路と防ぎ方は `AGENTS.md` の「置換でバックスラッシュを壊さない」
- `pyn.intake` で管理している知識体系には直接書き足さない。提案を書いて `evaluate` し、承認(`approve`)は人に任せる([知識は記憶する前に審査し、承認されたものだけを反映する](#d-03))
- `pyn.query` はエージェントからは既定(`--for ai`)のまま使う。`withheld` のノードを読むために `--for human` を付けない([検索結果も PYN 文書として返し、人と AI で射影と保護の既定値を変える](#d-04))
- `pyn.db` の DB は生成物。書き込まず、文書を `pyn patch` で直してから作り直す。コミットしない([SQLite への射影も生成物にとどめ、往復で射影であることを保証する](#d-05))
- 本体に標準ライブラリの外の依存を足さない。要る層は、pyn に依存する別のパッケージにする。外のパッケージが使う名前(`tests/test_public_api.py`)を消すと、版の先頭が上がる([物理の層は別のパッケージ(ppyn)に分け、本体は標準ライブラリだけを守る](#d-06))
- 予定タスクは完了(t-01〜t-33)。次に何をするかは [着手候補](#backlog)

## <a id="backlog"></a>着手候補

<sub>`backlog` `backlog`</sub>

予定していた t-01〜t-33 は完了している。ここにあるのは **候補** であり、やると決まったものではない。着手するときは `task` ノードとして [実装計画](#plan) に足すこと。

### <a id="backlog.readme"></a>README.md を射影として足す

<sub>`idea` `backlog.readme`</sub>

- `priority`: `low`
- `status`: `done`

GitHub のトップに説明が出ない。他の生成物と同じく `docs/readme.pyn` → `README.md` の射影として足すのが筋。`tools/build_docs.py` の `DOCS` に1行足すだけで済む。

済み(公開の準備として)。`docs/readme.pyn`(正本)→ `README.md`。あわせて `LICENSE`(MIT)を置いた。

### <a id="backlog.trial"></a>実運用で3つの指標を測る(いちばん価値が高い)

<sub>`idea` `backlog.trial`</sub>

- `priority`: `high`
- `status`: `candidate`

「PYN が本当に良いか」は意見ではなく数字で決められる。次に扱う文書 2〜3 本を PYN で運用し、次を測る。

- AI の編集失敗率は下がったか(パッチ失敗・手戻りの回数)
- 人間が ID 規律を保てるか(`check_ids` / `pyn check` が落ちる頻度)
- 生成物を手で編集する事故が起きるか(テストが検出するので数えられる)

現時点で未検証なのは、**他エージェント(Codex CLI)での実運用**と、**複数人・数か月の運用**である。

最初の外部運用(2026-10)で見つかったのは、形式ではなく CLI の不具合 3 件だった([効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18) / [出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19))。上の 3 指標はまだ測っていない。

1.2.0 で知識管理の拡張([ChatGPT の実験版 v0.3(知識関係・文書間リンク・影響分析・安全検査)を取り込む](#t-24) / [知識の取り込み審査(pyn.intake)— 記憶する前に評価し、承認されたものだけを反映する](#t-26))が入ったので、測る対象が増えた。`pyn.intake` を実際の知識体系で回し、誤って却下・review にしたもの(誤検出)と、通してしまった誤り(見逃し)を数えれば、審査の規則を数字で直せる。

### <a id="backlog.note-syntax"></a>見送り: `##` を「直後のノードに結合する注記」にする案

<sub>`idea` `backlog.note-syntax`</sub>

- `priority`: `low`
- `status`: `declined`

[コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02) で見送った案B。結合規則が一意なので [正準化の仕様と往復テストが必須](#cost-2) は壊さないが、得られるのは記法の楽さだけで、能力は散文や `note:` 属性と同じ。宣言の直前に短い理由を書きたい欲求が実運用で残るようなら再検討する。

**決定(2026-11-22・オーナー): 見送る。** 得られるのは記法の楽さだけで、能力は散文や `note:` 属性と同じである([コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02))。動機だった「patch のたびにコメントを手で戻す」作業は [docs/*.pyn の先頭コメントを生成物側の注記に移す](#t-23) で無くなった。実運用で要望が出たら、そのとき候補に戻す。

### <a id="backlog.ecosystem"></a>エコシステムの穴を埋めるか決める

<sub>`idea` `backlog.ecosystem`</sub>

- `priority`: `low`
- `status`: `deferred`

`.pyn` は GitHub 上ではただのテキストで、diff レビュー・折りたたみ・検索補完・LSP が無い。[止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) の「射影だから既存資産を継承できる」は正しいが、**継承できないもの**もこれだけ残っている。埋めるか、割り切るかは実運用の結果を見てから決める。

**決定(2026-11-22・オーナー): LSP などは作らず、割り切る。** 自作はフォーマッタ 1 本とハイライタだけ、という [止揚3: 新しい『形式』ではなく新しい『射影』として定義する](#s-03) の約束を崩すほどの需要は見えていない。差分を読むなら投影B、探すなら `pyn.query` で代わりになっている。判断の材料は [実運用で3つの指標を測る(いちばん価値が高い)](#backlog.trial) の結果なので、それが出るまで保留する。

### <a id="backlog.packaging"></a>pip で入れられるようにする(pyproject.toml)

<sub>`idea` `backlog.packaging`</sub>

- `priority`: `medium`
- `status`: `done`

外部プロジェクトの `Handover.pyn` を更新するのに、このリポジトリの clone が要った。`.pyn` は「sed で直さず `pyn patch` で書き換える」形式なので、**ツールが手元に無いことは、そのまま形式が使えないことになる**。

本体は標準ライブラリのみなので、`pyproject.toml` と console script(`pyn`)を足すだけで済むはず。PyPI に出すか、少なくとも `pip install git+https://...` で入れられる形にする。

済み([pip で入れられるようにする(pyproject.toml)](#t-20))。PyPI には出していない。

### <a id="backlog.doc-comments"></a>docs/*.pyn の先頭コメントを、patch のたびに手で戻さずに済むようにする

<sub>`idea` `backlog.doc-comments`</sub>

- `priority`: `low`
- `status`: `done`

`docs/agents.pyn` と `docs/readme.pyn` の 1 行目の `#` コメント(「この文書の正本。… 手で編集しない」)は、patch のたびに消える([コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02) のとおり)。第6セッションだけで 4 回、手で戻した。[コメント(#)は保存しない。残したい「なぜ」はデータとして書く](#d-02) の推奨どおり、内容をデータ(`note:` 属性か散文)へ移せば手作業が要らなくなる。`tools/build_docs` が生成物の側に同じ注記を出しているなら、コメントそのものを消してもよい。

済み([docs/*.pyn の先頭コメントを生成物側の注記に移す](#t-23))。

### <a id="backlog.tools-stdio"></a>tools/ のメッセージも UTF-8 で出す

<sub>`idea` `backlog.tools-stdio`</sub>

- `priority`: `low`
- `status`: `done`

`tools/` の 4 本は pyn の CLI を通らないので、Windows では標準出力が今も cp932 になる。日本語は表示が化けるだけで、今のところ落ちる経路は見つかっていない。`pyn.cli.use_utf8_stdio()` を呼べば CLI と揃う([出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19) / [CLI の書き出しを OS によらず LF にする](#t-21))。

済み([tools/ のメッセージも UTF-8 で出す](#t-22))。

### <a id="backlog.first-patch-diff"></a>手書きの .pyn に初めて patch を当てたときの差分を予告する

<sub>`idea` `backlog.first-patch-diff`</sub>

- `priority`: `low`
- `status`: `done`

手で書かれてきた `.pyn` に初めて patch を当てると、正準化で属性がキー順に並び、子ノードの前に空行が入る。外部プロジェクトでは、中身の変更 2 行に対して差分が 114 行になった。仕様どおり(attrs はキー昇順、[出力の文字コードと空行で事故らない(cp932 の stdout / patch の空行)](#t-19))だが、`pyn check` が「正準形ではない(次の patch で整形される)」と知らせるだけでも、利用者は整形だけのコミットを先に切れる。

済み([check が、次の patch で入る整形を先に知らせる](#t-29))。

### <a id="backlog.pypi"></a>PyPI に出すか決める

<sub>`idea` `backlog.pypi`</sub>

- `priority`: `low`
- `status`: `deferred`

いまは `pip install git+https://github.com/dataclock-jp/pyn.git` で入れる([pip で入れられるようにする(pyproject.toml)](#t-20))。PyPI の `pyn` という名前は、2026-10 時点で配布物が見つからなかった(名前が登録済みかどうかは未確認)。出すなら `README.md` の英語の説明を厚くし、タグからの自動公開を CI に足す。

2026-11-22 に確かめたところ、PyPI の `pyn` という名前は別の配布物(0.0.1 が 1 つだけ)に取られていた。出すなら別の名前が要る(コマンド名とパッケージ名は `pyn` のままにできる)。

**決定(2026-11-22・オーナー): 今は出さない。** 名前が取られていること(上)に加えて、読み方の規則がまだ変わっている([仕様の判断が要るとして残した 4 件を直す(参照の終わり / 重複属性 / rename / 行またぎ)](#t-31) の 1.5.0)。PyPI に出した版は取り消しにくく、互換性の約束が重くなる。`pip install git+https://...` で困っていないので、オーナー以外の利用者が現れたときに考え直す。

### <a id="backlog.approval-auth"></a>承認記録の真正性を担保するか決める

<sub>`idea` `backlog.approval-auth`</sub>

- `priority`: `medium`
- `status`: `decided`

`pyn.intake` の承認記録は JSON で、作ったのが本当に人かどうかは保証していない([知識は記憶する前に審査し、承認されたものだけを反映する](#d-03))。エージェントが `approve` を実行できる環境では「承認されたものだけ」が形だけになる。署名(鍵は人だけが持つ)を付けるか、承認をホスト側の UI に限るかを、実運用の形を見て決める。

**決定(2026-11-22・オーナー): 署名は入れない。エージェントに `approve` を実行させない設定で塞ぐ。**

- 署名は、鍵をエージェントの手の届かない場所に置けて初めて意味がある。同じマシンでシェルを使えるエージェントは鍵のファイルも読めるので、一人で運用している今は手間だけが増える
- 代わりに、知識体系を置いているプロジェクトの Claude Code の設定に拒否の規則を入れ、承認は人が `!` を付けて自分で打つ。書き方は `docs/knowledge-intake.md` の「防御境界と限界」にある。取り込み審査を使っているプロジェクトには、同じ日に入れた
- 強制であって証明ではない(別の書き方で実行しうる)。承認者が複数人になったとき、または CI で `admit` を回すようになったときに、署名を検討し直す

### <a id="backlog.ci-node20"></a>CI の action を Node.js 24 対応の版へ上げる

<sub>`idea` `backlog.ci-node20`</sub>

- `priority`: `low`
- `status`: `done`

`actions/checkout@v4` と `actions/setup-python@v5` が Node.js 20 向けで、CI のログに非推奨の警告が出ている(今は Node.js 24 で強制的に動かされている)。`ubuntu-latest` も Ubuntu 26 へ移行中。動かなくなる前に版を上げる。

版を上げた(2026-11-22)。`actions/checkout@v7` と `actions/setup-python@v7` で、どちらも Node.js 24 で動く。版は各リポジトリの最新リリースと `action.yml` の `using:` を見て決めた。v1.4.1 の push で、テスト(3.11 / 3.14)と install(Ubuntu / Windows)の全ジョブが通ることを確かめた。`ubuntu-latest` の指定はそのままにしてある。

### <a id="backlog.query-sqlite"></a>検索の段階 2: 正準形を SQLite へ射影する

<sub>`idea` `backlog.query-sqlite`</sub>

- `priority`: `medium`
- `status`: `done`

[複数文書の検索(pyn.query)— 検索語を含む文を、一つの PYN 文書として射影する](#t-27) の続き。ノード・属性・散文・辺(子・`@id`・`depends`・`cites`・relation・文書間参照)を表に落とし、SQL で JOIN や再帰 CTE を書けるようにする(「`status=todo` の task のうち d-03 を参照しているもの」「t-24 に推移的に依存しているもの全部」など)。標準ライブラリの `sqlite3` で足り、FTS5 の trigram で全文索引も張れる。

守ること: DB は正本ではなく生成物(読み取り専用で開き、コミットしない)。書き込みは `pyn patch` を通す。順序の列を持たせて「DB → 正準形」で元に戻ることを往復テストで保証すれば、索引ではなく射影を名乗れる。trigram は 2 文字以下の語(「承認」など)を索引で引けないので、その場合は全件走査に落とす。FTS5 の有無は Python の SQLite しだいなので、無い環境でも段階 1 の検索は動くようにしておく。

済み([検索の段階 2: 正準形を SQLite へ射影する(pyn.db)](#t-28) / [SQLite への射影も生成物にとどめ、往復で射影であることを保証する](#d-05))。

### <a id="backlog.ref-boundary"></a>参照の終わりと、URL の中の `@` をどう扱うか決める

<sub>`idea` `backlog.ref-boundary`</sub>

- `priority`: `medium`
- `status`: `done`

[通読で見つけた欠陥とセキュリティの穴を直す](#t-30) で見つけたが、直すと参照の文法が変わるので残した。

- 英文で文末に参照を書くと、ピリオドまで ID に含まれる(ID に `.` と `-` を許しているため)。リンク切れとして検査で落ちるので黙って壊れはしないが、書き手には理由がわかりにくい
- URL の中の `@` も参照になる(`https://example.com/@name/post` の `name`)。正当な URL を書いただけで `pyn check` が落ちる。いまはバッククォートで囲めば避けられる

直すなら、参照は英数字か `_` で終わるものとし、リンクの行き先と裸の URL を参照の対象から外す。抽出・HTML・Markdown・rename・検索が同じ規則を使うので、一か所にまとめてから変える。

済み([仕様の判断が要るとして残した 4 件を直す(参照の終わり / 重複属性 / rename / 行またぎ)](#t-31))。

### <a id="backlog.dup-attr"></a>同じ属性を 2 回書いたとき、黙って後勝ちにしない

<sub>`idea` `backlog.dup-attr`</sub>

- `priority`: `low`
- `status`: `done`

`.pyn` で同じキーを 2 回書くと、エラーにも警告にもならず後のほうが残る([通読で見つけた欠陥とセキュリティの穴を直す](#t-30) で確認)。[コメントの位置づけを実態に合わせ、消える前に警告する](#t-14) / [効かないフラグを黙って無視しない(patch --dry-run を実装する)](#t-18) の「黙って捨てない」に照らせば、エラーにするのが筋である。ただし、いま通っている文書が読めなくなりうるので、外で使っている文書を確かめてから決める。

済み([仕様の判断が要るとして残した 4 件を直す(参照の終わり / 重複属性 / rename / 行またぎ)](#t-31))。

### <a id="backlog.rename-attrs"></a>rename で、属性の中の ID も張り替えるか決める

<sub>`idea` `backlog.rename-attrs`</sub>

- `priority`: `medium`
- `status`: `done`

`rename` が張り替えるのは散文の参照だけで、`depends: [t-01]` のように属性に書いた ID は古いまま残る([通読で見つけた欠陥とセキュリティの穴を直す](#t-30) で確認)。本体は属性の値を参照として扱っていないので検査にもかからないが、`pyn.db` と `pyn.knowledge` はそれを辺として読む。張り替えるなら「値が改名前の ID と一致する文字列」を対象にするしかなく、たまたま同じ文字列の値まで変えてしまう。張り替えずに、残っていることを知らせるだけにする手もある。

済み([仕様の判断が要るとして残した 4 件を直す(参照の終わり / 重複属性 / rename / 行またぎ)](#t-31))。

### <a id="backlog.guard-linewrap"></a>安全検査の規則が、行をまたぐ書き方に当たらない

<sub>`idea` `backlog.guard-linewrap`</sub>

- `priority`: `medium`
- `status`: `done`

`pyn.guardrails` の規則の多くは 1 行の中だけを見る。手口を 2 行に折り返して書けば当たらない([通読で見つけた欠陥とセキュリティの穴を直す](#t-30) で確認)。検索の抜き出しは、つないだ形も検査するようにして塞いだが、ファイル単位の検査(`safe_read`)と `pyn.intake` は元の形しか見ていない。行をつないだ形でも検査すれば塞げるが、無関係な行どうしがつながって誤検出が増える。段落の単位でつなぐのが落としどころだと思われる。字面の検査は安全の証明ではない、という前提(`AGENTS.md`)は変わらない。

済み([仕様の判断が要るとして残した 4 件を直す(参照の終わり / 重複属性 / rename / 行またぎ)](#t-31))。

## <a id="artifacts"></a>成果物

<sub>`artifacts` `artifacts`</sub>

### <a id="artifacts.existing"></a>既存

<sub>`group` `artifacts.existing`</sub>

- `Handover.pyn` — **正本**(このファイル)
- `Handover.md` / `Handover.html` / `build/Handover.canonical.json` — その射影(手で編集しない)
- `PROGRESS.md` — セッションごとの作業記録(手書き。経緯の要約は [これまでの経緯(セッション単位)](#history))
- `README.md` — リポジトリの説明(正本 `docs/readme.pyn`)。`LICENSE` は MIT
- `AGENTS.md` — エージェント向け操作ガイド(正本 `docs/agents.pyn`)。`CLAUDE.md` はその案内
- `docs/prose-dialect.pyn` `.md` — 散文方言の仕様
- `docs/db.pyn` `docs/query.pyn` `docs/knowledge-intake.pyn` `docs/knowledge-memory.pyn` `docs/cross-file-links.pyn` `docs/impact-security.pyn`(と `.md`)— 検索と知識管理の拡張の仕様([ChatGPT の実験版 v0.3(知識関係・文書間リンク・影響分析・安全検査)を取り込む](#t-24) / [知識の取り込み審査(pyn.intake)— 記憶する前に評価し、承認されたものだけを反映する](#t-26) / [複数文書の検索(pyn.query)— 検索語を含む文を、一つの PYN 文書として射影する](#t-27) / [検索の段階 2: 正準形を SQLite へ射影する(pyn.db)](#t-28))
- `pyn/` — model, parser, values, formatter, refs, repair, patch, schema, autoid, render_html, render_md, cli(本体)/ knowledge, xrefs, impact, guardrails, intake, query, db(拡張。`python -m pyn.<名前>`)
- `tools/` — handover_to_pyn, build_schema, build_docs, check_ids(いずれも `--check` あり。出力は CLI と同じく UTF-8・LF)
- `schema/canonical.schema.json` — `pyn/model.py` からの生成物
- `editors/vscode/` — シンタックスハイライト
- `samples/auth-spec.pyn` — 実物のサンプル。`samples/intake/` `samples/agent-memory.pyn` `samples/xrefs/` `samples/impact/` は拡張のサンプル
- `retired-ids.txt` — 意図的に廃止した ID の記録
- `tests/` — roundtrip / repair / patch / render_md / schema / prose_dialect / comments / grammar / docs / handover / autoid / packaging / tools / knowledge / xrefs / impact / guardrails / intake / extensions_cli / render_html_links / query / db / check_format / hardening / backlog_t31
- `pyproject.toml` — pip で入れるための定義([pip で入れられるようにする(pyproject.toml)](#t-20))
- `.github/workflows/ci.yml` — テスト(3.11 / 3.14)+ 生成物の追従 + ID 消失検出 + install ジョブ

### <a id="artifacts.planned"></a>予定

<sub>`group` `artifacts.planned`</sub>

なし。予定していたタスクは完了している。着手候補は [着手候補](#backlog) を参照。
