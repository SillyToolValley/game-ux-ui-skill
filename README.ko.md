# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · [中文](README.zh.md) · **한국어** · [日本語](README.ja.md)

Claude Code를 비롯해 SKILL.md를 읽는 AI 에이전트가 **게임** UI(HUD, 로비, 상점, 결과, 설정)를 설계하고,
개편하고, 점검하게 돕는 스킬입니다. 스크린샷을 비교하고 재는 작은 명령줄 도구 `ui-ref`가 함께 들어 있습니다.

0.6은 실제 유니티 게임의 UI를 개편하며 겪은 일과, 최근 공개된 디자인 스킬·연구를 조사한 결과를 바탕으로
다시 썼습니다.

![로비 화면 네 장: 개편 전, 고른 시안, 재질만 바꾼 화면, 배치까지 다시 짠 화면](docs/showcase/grenade/01-lobby-reskin-vs-recompose.jpg)

*Grenade Party, 2026년 12월. 3번은 버튼이 전부 새것인데도 화면은 아직 시안과 다릅니다. 4번에서 배치를
다시 짰습니다.*

## 설치

스킬 폴더를 프로젝트에 복사합니다. 모든 프로젝트에서 쓰려면 `~/.claude/skills/`에 넣습니다.

```bash
git clone https://github.com/SillyToolValley/game-ux-ui-skill
mkdir -p your-game/.claude/skills
cp -r game-ux-ui-skill/.claude/skills/game-ux-ui-design your-game/.claude/skills/   # 예전 폴더가 있으면 먼저 지웁니다
# 명세 문서도 만들 때만:
cp -r game-ux-ui-skill/.claude/skills/game-ui-spec your-game/.claude/skills/
```

명령줄 도구는 없어도 됩니다.

```bash
cd game-ux-ui-skill
python -m pip install -e .              # compare, 인터레이스가 아닌 8비트 PNG 캡처 measure
python -m pip install -e ".[browser]"   # shot, audit, 팔레트 추가
playwright install chromium
```

그다음에는 평소 말로 시키면 됩니다. "로비가 싸구려 같아. 새 상점 화면에 맞춰 개편해 줘", "레벨업 화면을
만들어 줘. 잘 만든 게임 캡처는 이거야."

## 하는 일

| 지금 상태 | 스킬의 작업 방식 |
| --- | --- |
| 새 게임의 새 화면 | **앵커 루프.** 출시된 게임 화면 하나를 골라 재고, 내 화면을 만들고, 둘을 나란히 비교합니다. 최대 세 번 하고 가장 나은 것을 남깁니다. |
| 모습을 바꿔야 하는 기존 게임 | **개편.** 화면 목록, 같은 화면 세 장에 그린 방향 세 가지, 결정표, 엔진 안 부품 시험대, 한 화면 끝까지, 그다음 나머지. |
| 완성된 화면이 하나 있는 게임 | **그 화면에 맞추기.** 그 화면의 부품이 각각 무슨 일을 하는지 적고, 그대로 다시 쓰고, 두 화면을 나란히 비교합니다. |
| 다 된 것처럼 보이는 화면 | **실제 게임에서 확인.** 실제 캡처, 극단적인 상태, 실제 클릭과 패드 포커스, 번역문이 길어지는 언어, 글자 높이와 대비 측정. |

작은 수정은 그 수정과 관련된 확인만 합니다.

### 지키는 규칙

- 재질 교체는 개편이 아닙니다. 시안의 배치가 다르면 옛 배치에 새 재질을 입혀도 시안이 되지 않습니다.
- 튀어나와 보이면 눌려야 합니다. 강조색은 화면에 하나, 다음 행동이나 선택된 것에만 씁니다.
- 작은 화면용 배치를 하나 더 만들기 전에 먼저 덜어냅니다.
- 스타일 기준은 오늘의 게임 화면입니다. 작년 컨셉아트가 아닙니다.
- 한 번에 고칠 차이는 최대 세 개, 각각 잘라낸 그림이나 숫자를 붙입니다. 없으면 없다고 합니다.
- 확인하지 않은 것은 확인하지 않았다고 말합니다.

## 도구

| 명령 | 하는 일 | 필요한 것 |
| --- | --- | --- |
| `ui-ref anchor add` / `show` | 내 화면마다 참고 화면 하나를 출처, 측정 양식과 함께 보관 | Python |
| `ui-ref compare` | 나란히 보는 페이지. 흐림, 흑백, 안내선, 겹쳐 보기, 지난 라운드 | Python |
| `ui-ref measure` | **새 기능.** 엔진 캡처를 포함한 모든 스크린샷에서 글자 높이와 대비를 잽니다. 가장 나쁜 자리는 글자 주변 픽셀로 추정합니다. `--versus`는 두 영역이 색 없이도 구분되는지 봅니다 | 인터레이스가 아닌 8비트 PNG는 Python만 |
| `ui-ref shot` | HTML 빌드를 찍고 라운드를 시작 | browser 추가 설치 |
| `ui-ref audit` | HTML 빌드의 글자 크기, 대비, 안전 영역, 잘림, 포커스. **새 기능:** `--stress-text`는 두 글자 이상인 문구를, 영어 원문을 유럽 언어로 번역했을 때 평균 길이의 하한까지 늘려 봅니다 | browser 추가 설치 |

```text
$ ui-ref measure capture.png --box 390,246,106,36
Text #dedbcd on #2f6db5
Height: 18 px top to bottom
Contrast: 3.8:1 typical, 3.8:1 at the worst spot nearby
FAIL: contrast 3.8:1 is under 4.5:1
```

`measure`는 색과 크기가 같은 글자 한 줄씩 잽니다. 외곽선, 빛 번짐, 복잡한 배경은 잘못 읽을 수 있으니 출력된 두 색을 화면과
맞춰 보세요. `measure`와 `audit`는 최저 기준을 못 지킨 곳을 찾습니다. 좋은 화면인지는 말해 주지 못합니다.

## 근거

**개발 중인 실제 게임 하나.** Grenade Party는 2026년 8월부터 12월까지 UI 방향을 여러 번 바꾼 뒤에야
지금의 개편이 자리를 잡았습니다. 실패한 시도는
[`overhaul.md`](.claude/skills/game-ux-ui-design/references/overhaul.md)에 적었습니다. 퇴짜 맞은 그림 교체,
자기 시안과 어긋난 명세, 화면이 쓰기도 전에 완성부터 한 에셋 묶음 같은 것들입니다. 한 팀의 경험이지
연구 결과가 아닙니다.

![완성된 트레이닝 센터 화면(영어)](docs/showcase/grenade/02-training-center.jpg)

**플랫폼 문서.** 글자, 대비, 터치 수치는 2027-01-01에 원문을 다시 읽고
[`platform-numbers.md`](.claude/skills/game-ux-ui-design/references/platform-numbers.md)에 링크했습니다.

**연구**와 그 한계:

- 그림을 보고 하는 비평은 첫 라운드에 가장 도움이 되고, 마지막 것보다 가장 나은 것을 남기는 편이 낫습니다
  ([2604.05839](https://arxiv.org/abs/2604.05839)).
- 모델은 멀쩡한 화면에서도 결함을 찾아냈다고 합니다([2611.10234](https://arxiv.org/abs/2611.10234)). 그래서
  비평에 할당량을 두지 않습니다.
- 간결한 스킬이 모든 것을 담은 스킬보다 훨씬 도움이 됐습니다. 다만 후자의 표본이 작습니다
  ([2602.12670](https://arxiv.org/abs/2602.12670)). 그래서 명세 파이프라인을 따로 떼었습니다.
- 참고 스크린샷이 생성된 게임 UI를 낫게 한다는 통제 실험은 찾지 못했습니다. 앵커 루프는 실무 방식이지
  증명된 방법이 아닙니다.

**참고한 다른 스킬:** Anthropic의 `frontend-design`과 `skill-creator`,
[impeccable](https://github.com/pbakaus/impeccable),
[hallmark](https://github.com/Nutlope/hallmark),
[emilkowalski/skills](https://github.com/emilkowalski/skills),
[taste-skill](https://github.com/Leonxlnx/taste-skill),
[Unity 스킬](https://github.com/Unity-Technologies/skills),
[Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios). 문장을 베낀 것은 없습니다.

## 작은 블라인드 시험 하나

과제는 같고 결과물은 하나씩입니다. 옛 로비를 이미 완성된 화면의 모습으로 다시 만들게 했습니다. 만든 쪽은
Claude Opus 에이전트이고, 새 에이전트가 어느 것이 무엇인지 모른 채 순서를 섞은 화면을
심사했습니다.

| 라운드 | 결과 |
| --- | --- |
| 0.6 초안, 0.5, 스킬 없음 | 두 심사자 모두 0.5가 1위, 차이는 작음. 0.6은 스킬 없음과 동점 |
| 고친 0.6, 0.5, 스킬 없음 | 한 명은 0.6, 한 명은 0.5가 1위 |
| 같은 셋을 GPT 모델이 심사 | 0.6이 1위, 스킬 없음 2위, 0.5가 3위 |

초안에는 완성된 화면과 비교하라는 안내가 빠져 있었고, 지금은 다시 들어 있습니다. 결과물은 모두 비슷했습니다.
보고 따를 완성 화면이 있다는 점이 가장 크게 작용했습니다. 무언가를 증명하기에는 너무 작은 시험이며, 엔진 안
점검이나 게임 전체 개편은 시험하지 않았습니다. 시험 뒤에 안내문을 더 다듬었고, 그 부분은 다시 시험하지 않았습니다.

## 명세와 인계

화면 계약서, 와이어프레임, 클릭 가능한 프로토타입, 엔진 뼈대 코드는
[`game-ui-spec`](.claude/skills/game-ui-spec/) 스킬로 옮겼습니다. `ui-ref spec` 명령은 그대로이며
[docs/spec-pipeline.ko.md](docs/spec-pipeline.ko.md)에 설명이 있습니다. 이미 있는 화면을 기록할 때 쓰세요.

## 참고 이미지

갤러리 사이트는 어느 게임이 그 화면을 잘 만들었는지 찾는 데만 쓰고, 캡처는 직접 하세요. Game UI
Database의 robots.txt(2026년 11월 확인)는 AI 에이전트를 막고 있어 `ui-ref collect`도 거부합니다. 다른
게임의 에셋을 내 게임에 넣어 출시하지 마세요.

## 라이선스

MIT — [LICENSE](LICENSE) 참고. Grenade Party 이미지는 © SillyToolValley이며 예시로 실은 것으로, MIT
라이선스에 포함되지 않습니다.

[변경 기록](CHANGELOG.md) · [기여 안내](CONTRIBUTING.md) · [보안 정책](SECURITY.md)
