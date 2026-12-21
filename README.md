# PYN

> このファイルは docs/readme.pyn から生成されています(手で編集しないこと)。 生成: `python -m tools.build_docs`

## <a id="rd-overview"></a>概要

<sub>`section` `rd-overview`</sub>

PYN(`.pyn`)は、**JSON と HTML の良いとこ取り**をねらった、Python 風の文書形式です。
仕様書・設計メモ・引継ぎ文書のように、人間が読み、AI が書き換える文書のために作りました。

中心にある主張はひとつだけです。

> 真実は「型と ID を持つノードの集合と、その間の辺」である。
> `.pyn` も JSON も HTML も Markdown も、すべて再生成可能な射影にすぎない。

*PYN is a Python-like document format where the source of truth is a graph of typed,
ID-addressed nodes. The indented `.pyn` text, canonical JSON, HTML and Markdown are all
regenerable projections of it. Documentation is currently Japanese only.*

## <a id="rd-example"></a>見た目

<sub>`section` `rd-example`</sub>

```
spec auth "認証システム仕様":
  version: 1.2
  status: draft

  decision d-01 "なぜ PKCE か":
    chosen: "OAuth2 + PKCE"
    rejected: ["Implicit Flow", "独自トークン"]

  task auth-01 "認可エンドポイント実装":
    est: 3d
    depends: [d-01]
```

構文は 4 つだけです。

- `type id "title":` — ノード宣言。子はインデントで持つ
- `key: value` — 属性(スカラーか、スカラーの配列)
- 三連引用符の行で囲んだ散文ブロック — 中身は Markdown。`@id` と書くと他のノードへの**参照(グラフの辺)**になり、存在しない ID を指すと検証で落ちる
- `# ...` — コメント(作業メモ。正準形には保存されない)

実物は `samples/auth-spec.pyn` にあります。

## <a id="rd-why"></a>何がうれしいか

<sub>`section` `rd-why`</sub>

- **構造はインデントではなく ID が持つ。** インデントは見た目の手がかりで、壊れても ID から検出・修復候補の提示ができる。親子を `^parent` だけで表すフラット形(投影B)もあり、行番号に依存しない
- **AI には ID 宛のパッチで書き換えさせる。** 文字列置換ではないので、行がずれても当たり、失敗したら文書は元のまま(全か無か)
- **生成物と正本を取り違えない。** HTML / Markdown / JSON はいつでも作り直せる射影なので、手で直す理由がない。追従はテストと CI が強制する
- **散文中の参照は検証される。** `@id` のリンク切れは `pyn check` と CI で落ちる
- **本体は Python の標準ライブラリだけ。** 外部依存はない(テストに pytest を使うのみ)。標準ライブラリの外のものが要る層は、pyn に依存する別のパッケージとして作る(物理の層 [ppyn](https://github.com/dataclock-jp/ppyn) など)

## <a id="rd-start"></a>使い方

<sub>`section` `rd-start`</sub>

Python 3.11 以上が要ります。PyPI には置いていないので、GitHub から pip で入れます。

```bash
pip install git+https://github.com/dataclock-jp/pyn.git
pyn check doc.pyn                   # 往復 + 参照 + schema の検証
```

入れると `pyn` コマンドが使えます(`python -m pyn` と同じ)。外部依存はありません。

```bash
pyn json  doc.pyn          # 正準形 JSON へ
pyn a     doc.pyn          # 投影A(インデント形。人間が読む)へ
pyn b     doc.pyn          # 投影B(フラット形。行番号に依存しない)へ
pyn html  doc.pyn -o out.html
pyn md    doc.pyn -o out.md
pyn repair broken.pyn      # インデント破損の診断(自動修復はしない)
pyn id    draft.pyn        # ID の無い宣言に採番する
```

入力は `.pyn` でも `.json` でも構いません(同じ文書の別の射影なので)。

版を固定するときは、`pip install git+https://github.com/dataclock-jp/pyn.git@v2.0.0` のように、タグを付けて入れます。

Python から使うときは、`import pyn` して `parse` / `canonicalize` / `dumps` / `apply_patch` などを呼びます。外から使ってよい名前(公開 API)は `AGENTS.md` の「外から使ってよい名前」にまとめてあり、`tests/test_public_api.py` が固定しています。ほかの名前は、予告なく変わります。

開発に加わる場合は clone して、リポジトリの中で `python -m pyn …` と `python -m pytest tests -q` を使います。

## <a id="rd-patch"></a>AI に書き換えさせる

<sub>`section` `rd-patch`</sub>

宛先は行番号ではなく ID です。操作はファイルで渡します。

```bash
cat > ops.json <<'JSON'
[
  {"op": "set_attr", "id": "auth-01", "key": "status", "value": "done"},
  {"op": "add_prose", "id": "auth-01", "prose": "完了。次は auth-02。"}
]
JSON
pyn patch doc.pyn --ops ops.json --dry-run   # 当ててみるだけ
pyn patch doc.pyn --ops ops.json             # 適用(既定で上書き)
```

使える操作(`set_attr` / `add` / `move` / `rename` ほか)と、エージェントに守らせる規律は `AGENTS.md` にまとめてあります。Claude Code や Codex CLI に作業させるなら、まずこれを読ませてください。

## <a id="rd-docs"></a>ドキュメント

<sub>`section` `rd-docs`</sub>

| 文書 | 内容 |
|---|---|
| `AGENTS.md` | エージェント向けの操作ガイド。正本と生成物の対応、パッチの操作一覧、書くときの制約 |
| `docs/prose-dialect.md` | 散文ブロックに書いてよい Markdown の範囲 |
| `docs/knowledge-intake.md` | 知識の取り込み審査。記憶する前に出典・信頼性・矛盾を評価し、承認されたものだけを反映する(実験的) |
| `docs/query.md` | 複数文書の検索。検索語を含む文を一つの PYN 文書として返し、人は HTML、AI は `.pyn` で読む(実験的) |
| `docs/db.md` | SQLite への射影。ノード・属性・散文・辺を表に落とし、読むだけの SQL と全文索引で引く(実験的) |
| `docs/knowledge-memory.md` `docs/cross-file-links.md` `docs/impact-security.md` | 型付きの知識関係・文書間リンク・変更の影響分析と安全検査(実験的) |
| [ppyn](https://github.com/dataclock-jp/ppyn) | 物理の層 PPYN(別のリポジトリ。1.6 では `pyn.physics` だった)。射影どうしの関係表から、整合の検査・ヒルベルト空間の復元・時間の流れを計算する(実験的) |
| `Handover.md` | 設計に至った経緯と、受け入れた代償。判断の理由はすべてここにある |
| `samples/auth-spec.pyn` | 実物のサンプル |
| `editors/vscode/` | VS Code 用のシンタックスハイライト |

この README も含め、`.md` / `.html` の大半は `.pyn` からの生成物です(正本は `docs/*.pyn` と `Handover.pyn`)。PYN 自身の文書を PYN で書いています。

## <a id="rd-status"></a>状態

<sub>`section` `rd-status`</sub>

v2.0。仕様と実装はひととおり揃っていますが、運用実績はまだ少なく、実験的なプロジェクトです。
1.2 では、AI の知識管理に使う拡張(型付きの関係・文書間リンク・影響分析・安全検査・取り込み審査)を足しました。どれも本体の構文と正準形は変えていません。
1.3 では、複数の `.pyn` を横断して、検索語を含む文を一つの PYN 文書として返す検索(`pyn.query`)を足しました。
1.4 では、複数の `.pyn` を、生成物である SQLite の DB へ射影して、読むだけの SQL と(FTS5 が使える環境では)全文索引で引けるようにする `pyn.db` を足しました。
1.5 では、読み方を 3 つ変えました(同じ属性を 1 つのノードに 2 回書いた文書は断る、参照は英数字か `_` で終わる、URL の中の `@` は参照にしない)。
1.6 では、本体の構文と正準形は変えずに、実験的な物理の層 PPYN(`pyn.physics`)を足しました。
2.0 では、その物理の層を、別のリポジトリ [ppyn](https://github.com/dataclock-jp/ppyn) に分けました。本体は標準ライブラリだけで書く約束を守り、ppyn は pyn に依存して、計算の道具を選びません。`pyn.physics` が無くなったので版の先頭の数字を上げましたが、文書の読み方と整形は変えていません。`pyn.physics` を使っていた場合は、ppyn を入れて、`python -m pyn.physics` を `python -m ppyn` に、`from pyn import physics` を `from ppyn import physics` に読み替えてください(関数の名前は同じです)。あわせて、外のパッケージが使ってよい名前(公開 API)を、テストで固定しました。
未着手の候補は `Handover.md` の「着手候補」にあります。

## <a id="rd-license"></a>ライセンス

<sub>`section` `rd-license`</sub>

MIT。`LICENSE` を参照してください。
