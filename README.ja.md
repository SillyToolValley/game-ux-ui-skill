# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · [中文](README.zh.md) · [한국어](README.ko.md) · **日本語**

Claude Code（または SKILL.md を読む他のエージェント）が、UI アーティストと同じ順序で**ゲーム**の UI を作るためのスキルです。良い
参照画面を読み、ワイヤーフレームを組み、UI パーツを作り、そのパーツで画面を配置します。

<p>
  <a href="docs/showcase/grenade/clubhouse.jpg"><img src="docs/showcase/grenade/clubhouse.jpg" width="49%" alt="部室の画面"></a>
  <a href="docs/showcase/grenade/training-center.jpg"><img src="docs/showcase/grenade/training-center.jpg" width="49%" alt="トレーニングセンターの画面"></a>
  <a href="docs/showcase/grenade/garage.jpg"><img src="docs/showcase/grenade/garage.jpg" width="49%" alt="ガレージの画面"></a>
  <a href="docs/showcase/grenade/lobby.jpg"><img src="docs/showcase/grenade/lobby.jpg" width="49%" alt="部屋の一覧、選択中の部屋、おもちゃのような大きなボタンがあるゲームのロビー"></a>
</p>

*Unity で動いている Grenade Party の部室、トレーニングセンター、ガレージです。右下のロビーは、完成画面 1 枚と必要な機能の一覧をもとに、
Claude がこのスキルで作った HTML 1 ページです。*

## 画面ができるまで

Unity ゲーム Grenade Party のロッカー画面です。この画面を作った順序をスキルにまとめました。描き直した 1 を除き、
どれも実際の作業で作った画像です。クリックすると拡大できます。

<table>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-1-reference.jpg"><img src="docs/showcase/grenade/step-1-reference.jpg" alt="1. 参照画面"></a></td>
    <td><b>1. 参照画面</b><br><br>同じ役割をすでにうまく果たしているゲーム画面から始めます。大きさと配置を測り、残すもの、変えるもの、外すものを書き出します。<br><br><sub>ロッカーは Fall Guys と、どうぶつの森を参考にしました。他社の画面は掲載できないため、配置だけをブロックで描き直しています。</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-2-wireframe.jpg"><img src="docs/showcase/grenade/step-2-wireframe.jpg" alt="2. ワイヤーフレーム"></a></td>
    <td><b>2. ワイヤーフレーム</b><br><br>すべての要素を実際の大きさと実際の文言で配置します。順序、足りないもの、外すものは、絵を描く前にここで決めます。<br><br><sub>14 の要素に番号を付け、役割を 1 行ずつ書いています。</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-3-concept.jpg"><img src="docs/showcase/grenade/step-3-concept.jpg" alt="3. コンセプト画像"></a></td>
    <td><b>3. コンセプト画像</b><br><br>見た目がまだ決まっていないときだけ作ります。1 枚選び、従う点と、画像モデルが勝手に加えた点を分けます。<br><br><sub>AI で生成した画像です。素材としては使いません。</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-4-parts.jpg"><img src="docs/showcase/grenade/step-4-parts.jpg" alt="4. UI パーツ"></a></td>
    <td><b>4. UI パーツ</b><br><br>ボタン、タブ、パネル、入力欄、ゲージ、バッジ、アイコンキーを一度だけ作ります。通常、ホバー、押下、選択、無効の各状態もそろえます。<br><br><sub>Unity で描画した実物です。この 1 セットを全画面で使います。</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-5-screen.jpg"><img src="docs/showcase/grenade/step-5-screen.jpg" alt="5. 画面の配置"></a></td>
    <td><b>5. 画面の配置</b><br><br>ワイヤーフレームの位置にパーツと実データを入れ、動いているゲームで確認します。<br><br><sub>完成したロッカーです。配置は 2 のままです。</sub></td>
  </tr>
</table>

### 完成とする前に確認すること

- 最も長い名前、最大の数値、空の一覧、満杯の一覧、ロックとエラーの状態
- すべてのボタンをクリックとゲームパッドで操作し、どの画面からも戻れること
- ゲームが対応する全言語（文字が長くなる言語から）
- 動いているゲームのキャプチャで測った文字の高さとコントラスト
- 確認*していない*ことも一覧で伝えます

## こう頼むと、こうなります

| こう頼むと | 得られるもの |
| --- | --- |
| 「レベルアップ画面を作って。うまくできているゲームのキャプチャはこれ」 | HTML またはエンジン上で仕上げた画面と、キャプチャと並べて見られる比較ページ |
| 「完成したショップ画面に合わせてロビーを刷新して」 | ショップと同じボタン、パネル、色で組み直したロビー |
| 「UI 全体が安っぽい。作り直して」 | 自分のゲームの画面に描いた 3 つの案。1 つ選ぶと、まず 1 画面を完成させ、残りに広げます |
| 「発売前にこの画面を確認して」 | 読みにくい文字、切れた文字、パッドで届かないボタンの一覧。それぞれに切り抜きか数値が付きます |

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

## 入っているもの

| 構成 | 用途 |
| --- | --- |
| [`game-ux-ui-design`](.claude/skills/game-ux-ui-design/) スキル | 画面の設計、刷新、確認。[ワイヤーフレームとパーツ](.claude/skills/game-ux-ui-design/references/wireframe-and-parts.md)、[ゲーム全体の刷新](.claude/skills/game-ux-ui-design/references/overhaul.md)、[コンセプト画像](.claude/skills/game-ux-ui-design/references/concept-art.md)、[状態と動き](.claude/skills/game-ux-ui-design/references/feel-and-states.md)、[多言語](.claude/skills/game-ux-ui-design/references/text-and-localisation.md)、[プラットフォーム別の文字サイズ](.claude/skills/game-ux-ui-design/references/platform-numbers.md)、[Unity uGUI](.claude/skills/game-ux-ui-design/references/unity-ugui.md) のガイド付き（英語） |
| [`game-ui-spec`](.claude/skills/game-ui-spec/) スキル | 画面ができた後の仕様書、番号付きの詳細図、クリックできるプロトタイプ、エンジン用のひな形 |
| `ui-ref` コマンドラインツール | 画面と参照画面の比較、文字の測定 |

### 付属のツール

`compare` と `measure` は、Unity、Unreal、Godot のキャプチャを含むどのスクリーンショットにも使えます。

| コマンド | 内容 |
| --- | --- |
| `ui-ref compare` | 自分の画面と参照画面を並べて表示。ぼかし、グレースケール、重ね合わせに対応 |
| `ui-ref measure` | スクリーンショット内の文字の高さとコントラストを測定 |
| `ui-ref audit` | HTML 画面の文字サイズ、コントラスト、切れた文字、フォーカスを検査。`--stress-text` は翻訳で長くなった文字を試します |
| `ui-ref anchor` / `shot` | 画面ごとの参照画面を保管し、HTML 画面を撮影 |

```text
$ ui-ref measure capture.png --box 390,246,106,36
Text #dedbcd on #2f6db5
Height: 18 px top to bottom
Contrast: 3.8:1 typical, 3.8:1 at the worst spot nearby
FAIL: contrast 3.8:1 is under 4.5:1
```

小さすぎる文字や薄すぎる文字を見つけるツールです。良い画面かどうかは判断できません。込み入った背景では、合格でも目で確かめてください。

## 関連資料

- 仕様書とエンジン用ひな形のガイド：[docs/spec-pipeline.ja.md](docs/spec-pipeline.ja.md)
- 出典、テスト結果、限界：[docs/evidence.md](docs/evidence.md)（英語）
- 参照画面は自分でキャプチャし、他のゲームの素材を自分のゲームに入れて出荷しないでください。Game UI Database は robots.txt で
  AI エージェントを禁止しているため、`ui-ref collect` も受け付けません。

## ライセンス

MIT。[LICENSE](LICENSE) を参照。Grenade Party の画像は © SillyToolValley で、例として掲載しており、MIT ライセンスの対象外です。

[変更履歴](CHANGELOG.md) · [貢献ガイド](CONTRIBUTING.md) · [セキュリティポリシー](SECURITY.md)
