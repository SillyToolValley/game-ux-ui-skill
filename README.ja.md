# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · [中文](README.zh.md) · [한국어](README.ko.md) · **日本語**

気に入った画面を 1 枚、Claude Code（または SKILL.md を読む他のエージェント）に渡すと、ロビー、HUD、ショップ、リザルト、設定まで、
あなたの**ゲーム**の UI をそれに合わせて作るスキルです。

![部屋の一覧、選択中の部屋、おもちゃのような大きなボタンがあるゲームのロビー](docs/showcase/grenade/lobby.jpg)

*Claude がこのスキルで作ったロビーです（HTML 1 ページ）。渡したのは、ゲームの完成画面 1 枚と、ロビーに必要な機能の一覧です。
マップの絵は仮のものです。*

<p>
  <a href="docs/showcase/grenade/clubhouse.jpg"><img src="docs/showcase/grenade/clubhouse.jpg" width="32%" alt="部室の画面"></a>
  <a href="docs/showcase/grenade/training-center.jpg"><img src="docs/showcase/grenade/training-center.jpg" width="32%" alt="トレーニングセンターの画面"></a>
  <a href="docs/showcase/grenade/garage.jpg"><img src="docs/showcase/grenade/garage.jpg" width="32%" alt="ガレージの画面"></a>
</p>

*同じ見た目で Unity 上で動いている Grenade Party の部室、トレーニングセンター、ガレージです。これらの画面を作った進め方をスキルにまとめました。*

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

## 付属のツール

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

- 仕様書、ワイヤーフレーム、エンジン用のひな形：[`game-ui-spec`](.claude/skills/game-ui-spec/) スキルと
  [ガイド](docs/spec-pipeline.ja.md)
- 出典、テスト結果、限界：[docs/evidence.md](docs/evidence.md)（英語）
- 参照画面は自分でキャプチャし、他のゲームの素材を自分のゲームに入れて出荷しないでください。Game UI Database は robots.txt で
  AI エージェントを禁止しているため、`ui-ref collect` も受け付けません。

## ライセンス

MIT。[LICENSE](LICENSE) を参照。Grenade Party の画像は © SillyToolValley で、例として掲載しており、MIT ライセンスの対象外です。

[変更履歴](CHANGELOG.md) · [貢献ガイド](CONTRIBUTING.md) · [セキュリティポリシー](SECURITY.md)
