# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · [中文](README.zh.md) · [한국어](README.ko.md) · **日本語**

Claude Code など SKILL.md に対応したエージェントが、**ゲーム**の UI（HUD、ロビー、ショップ、リザルト、設定）を
設計、刷新、確認するのを助けるスキルです。スクリーンショットを比較・測定する小さなコマンドラインツール `ui-ref` が付属します。

0.6 は、実際の Unity ゲームの UI を刷新した経験と、最近公開されたデザインスキルや研究の調査をもとに書き直しました。

![ロビー画面 4 枚：刷新前、選んだコンセプト、素材だけ替えた画面、レイアウトを組み直した画面](docs/showcase/grenade/01-lobby-reskin-vs-recompose.jpg)

*Grenade Party、2026 年 12 月。3 ではボタンがすべて新しいのに、画面はまだコンセプトと違います。4 でレイアウトを組み直しました。*

## インストール

スキルのフォルダーをプロジェクトにコピーします。すべてのプロジェクトで使うなら `~/.claude/skills/` に置きます。

```bash
git clone https://github.com/SillyToolValley/game-ux-ui-skill
mkdir -p your-game/.claude/skills
cp -r game-ux-ui-skill/.claude/skills/game-ux-ui-design your-game/.claude/skills/   # 古いフォルダーがあれば先に削除
# 仕様書も作る場合だけ：
cp -r game-ux-ui-skill/.claude/skills/game-ui-spec your-game/.claude/skills/
```

コマンドラインツールは任意です。

```bash
cd game-ux-ui-skill
python -m pip install -e .              # compare と、8 ビット・非インターレース PNG キャプチャの measure
python -m pip install -e ".[browser]"   # shot、audit、パレットを追加
playwright install chromium
```

あとは普段の言葉で頼むだけです。「ロビーが安っぽい。新しいショップ画面に合わせて刷新して」「レベルアップ画面を作って。うまくできているゲームのキャプチャはこれ」。

## できること

| 今の状態 | スキルの進め方 |
| --- | --- |
| 新しいゲームの新しい画面 | **アンカーループ。** 発売済みゲームの画面を 1 つ選んで測り、自分の画面を作り、並べて比べます。最大 3 ラウンドで、最も良いものを残します。 |
| 見た目を変えたい既存のゲーム | **刷新。** 画面の棚卸し、同じ 3 画面で 3 つの方向、決定表、エンジン内の部品テスト台、1 画面を最後まで、それから残り。 |
| 完成した画面が 1 つあるゲーム | **その画面に合わせる。** 各部品の役割を書き出し、そのまま使い、2 つの画面を並べて比べます。 |
| 完成したように見える画面 | **実行環境で確認。** 実機キャプチャ、極端な状態、実際のクリックとパッドのフォーカス、訳文が長くなる言語、文字の高さとコントラストの測定。 |

小さな修正では、関係する確認だけを行います。

### 守るルール

- 素材の差し替えは再設計ではありません。コンセプトのレイアウトが違うなら、古いレイアウトに新しい素材を載せても届きません。
- 盛り上がって見えるものは押せること。強調色は 1 画面に 1 つ、次の操作か選択中のものだけです。
- 小さい画面用に 2 つ目のレイアウトを足す前に、まず減らします。
- スタイルの基準は今日のゲーム画面です。去年のコンセプトアートではありません。
- 1 ラウンドで挙げる差は最大 3 つ。それぞれに切り抜きか数値を添えます。0 でもかまいません。
- 確認していないことは、確認していないと書きます。

## ツール

| コマンド | 内容 | 必要なもの |
| --- | --- | --- |
| `ui-ref anchor add` / `show` | 自分の画面ごとに参照画面を 1 枚、出典と測定テンプレート付きで保管 | Python |
| `ui-ref compare` | 並べて比べるページ。ぼかし、グレースケール、ガイド、重ね合わせ、前のラウンド | Python |
| `ui-ref measure` | **新機能。** エンジンのキャプチャを含むあらゆるスクリーンショットで文字の高さとコントラストを測定。最も悪い箇所は文字の周囲の画素から推定します。`--versus` は 2 つの領域が色なしでも区別できるかを確認 | 8 ビット・非インターレース PNG は Python のみ |
| `ui-ref shot` | HTML ビルドを撮影してラウンドを開始 | browser 追加 |
| `ui-ref audit` | HTML ビルドの文字サイズ、コントラスト、セーフエリア、はみ出し、フォーカス。**新機能：** `--stress-text` は2 文字以上の見えている文字列（テキストのひと続き）をそれぞれ、英語から欧州言語へ翻訳したときの平均的な長さの下限まで伸ばす | browser 追加 |

```text
$ ui-ref measure capture.png --box 390,246,106,36
Text #dedbcd on #2f6db5
Height: 18 px top to bottom
Contrast: 3.8:1 typical, 3.8:1 at the worst spot nearby
FAIL: contrast 3.8:1 is under 4.5:1
```

`measure` は、色と大きさが同じ文字を 1 行ずつ測ります。縁取り、光のにじみ、込み入った背景は読み誤ることがあるので、出力された 2 色を画面と見比べてください。`measure` と `audit` は最低基準を下回る箇所を見つけます。良い画面かどうかは判断できません。

## 根拠

**開発中の実際のゲーム 1 本。** Grenade Party の UI は 2026 年 8 月から 12 月にかけて何度も方向を変え、ようやく今の刷新に落ち着きました。失敗した試みは
[`overhaul.md`](.claude/skills/game-ux-ui-design/references/overhaul.md) に載せています。却下された画像の差し替え、自分のコンセプトと食い違った仕様書、画面で使う前に作り終えた素材一式などです。1 チームの経験であり、研究ではありません。

![完成したトレーニングセンター画面（英語）](docs/showcase/grenade/02-training-center.jpg)

**プラットフォームの文書。** 文字、コントラスト、タッチの数値は 2027-01-01 に原文を読み直し、
[`platform-numbers.md`](.claude/skills/game-ux-ui-design/references/platform-numbers.md) にリンクしました。

**研究**とその限界：

- 画像に基づくレビューは最初のラウンドで最も役立ち、最後のものより最も良いものを残すほうが優れています（[2604.05839](https://arxiv.org/abs/2604.05839)）。
- モデルは問題のない画面でも欠陥を報告します（[2611.10234](https://arxiv.org/abs/2611.10234)）。そのため批評に件数のノルマはありません。
- 簡潔なスキルは網羅的なスキルよりずっと役立ちました。ただし後者の標本は小さいものです（[2602.12670](https://arxiv.org/abs/2602.12670)）。そのため仕様パイプラインは別のスキルにしました。
- 参照スクリーンショットが生成されたゲーム UI を良くすると示す対照実験は見つかりませんでした。アンカーループは実務の進め方であり、証明ではありません。

**考え方を参考にしたスキル：** Anthropic の `frontend-design` と `skill-creator`、
[impeccable](https://github.com/pbakaus/impeccable)、
[hallmark](https://github.com/Nutlope/hallmark)、
[emilkowalski/skills](https://github.com/emilkowalski/skills)、
[taste-skill](https://github.com/Leonxlnx/taste-skill)、
[Unity のスキル](https://github.com/Unity-Technologies/skills)、
[Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)。文章の転載はありません。

## 小さなブラインドテスト

課題は同じで、成果物は 1 つずつです。古いロビーを、完成済みの画面の見た目に作り直させました。作ったのは Claude Opus エージェントで、新しいエージェントが、どれがどれか知らされずに順番を入れ替えた画面を審査しました。

| ラウンド | 結果 |
| --- | --- |
| 0.6 の初稿、0.5、スキルなし | 2 名とも 0.5 が 1 位、差は小さい。0.6 はスキルなしと同点 |
| 修正した 0.6、0.5、スキルなし | 1 名は 0.6、もう 1 名は 0.5 が 1 位 |
| 同じ 3 つを GPT モデルが審査 | 0.6 が 1 位、スキルなしが 2 位、0.5 が最下位 |

初稿では完成済みの画面と比べる指示が抜けており、今は戻してあります。成果物はどれも近いものでした。手本にできる完成画面があることが、最も大きく効いています。何かを証明するには小さすぎるテストで、エンジン内の確認やゲーム全体の刷新は試していません。その後さらに文章を直しましたが、再テストはしていません。

## 仕様と引き継ぎ

画面の契約、ワイヤーフレーム、クリック可能なプロトタイプ、エンジン用のひな形は、別のスキル
[`game-ui-spec`](.claude/skills/game-ui-spec/) に移しました。`ui-ref spec` コマンドは変わりません。
[docs/spec-pipeline.ja.md](docs/spec-pipeline.ja.md) を参照してください。すでにある画面を記録するために使います。

## 参照画像

ギャラリーサイトは、どのゲームがその画面を最もうまく作っているかを知るために使い、キャプチャは自分で撮ってください。
Game UI Database の robots.txt（2026 年 11 月に確認）は AI エージェントを禁止しているため、`ui-ref collect` も拒否します。
他のゲームの素材を自分のゲームに入れて出荷しないでください。

## ライセンス

MIT。[LICENSE](LICENSE) を参照。Grenade Party の画像は © SillyToolValley で、例として掲載しており、MIT ライセンスの対象外です。

[変更履歴](CHANGELOG.md) · [貢献ガイド](CONTRIBUTING.md) · [セキュリティポリシー](SECURITY.md)
