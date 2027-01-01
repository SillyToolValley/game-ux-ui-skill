# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · [中文](README.zh.md) · **한국어** · [日本語](README.ja.md)

Claude Code(또는 SKILL.md를 읽는 다른 AI 에이전트)가 UI 아티스트처럼 순서대로 **게임** UI를 만들게 하는 스킬입니다. 좋은
레퍼런스를 읽고, 와이어프레임을 짜고, UI 에셋을 만든 다음, 그 에셋으로 화면을 배치합니다.

<p>
  <a href="docs/showcase/grenade/clubhouse.jpg"><img src="docs/showcase/grenade/clubhouse.jpg" width="49%" alt="부실 화면"></a>
  <a href="docs/showcase/grenade/training-center.jpg"><img src="docs/showcase/grenade/training-center.jpg" width="49%" alt="트레이닝 센터 화면"></a>
  <a href="docs/showcase/grenade/garage.jpg"><img src="docs/showcase/grenade/garage.jpg" width="49%" alt="차고 화면"></a>
  <a href="docs/showcase/grenade/lobby.jpg"><img src="docs/showcase/grenade/lobby.jpg" width="49%" alt="방 목록과 고른 방, 장난감 같은 큰 버튼이 있는 게임 로비"></a>
</p>

*유니티에서 돌아가는 Grenade Party의 부실, 트레이닝 센터, 차고입니다. 오른쪽 아래 로비는 완성 화면 하나와 필요한 기능 목록을
주고 Claude가 이 스킬로 만든 HTML 한 장입니다.*

## 화면이 만들어지는 과정

유니티 게임 Grenade Party의 라커 화면입니다. 이 화면을 만든 순서를 스킬로 정리했습니다.
다시 그린 1번을 빼면 모두 실제 작업에서 나온 그림이고, 누르면 크게 볼 수 있습니다.

<table>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-1-reference.jpg"><img src="docs/showcase/grenade/step-1-reference.jpg" alt="1. 레퍼런스"></a></td>
    <td><b>1. 레퍼런스</b><br><br>같은 일을 이미 잘하는 게임 화면에서 시작합니다. 크기와 배치를 재고, 살릴 것·바꿀 것·뺄 것을 적습니다.<br><br><sub>라커는 Fall Guys와 동물의 숲을 참고했습니다. 남의 게임 화면이라 배치만 블록으로 다시 그렸습니다.</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-2-wireframe.jpg"><img src="docs/showcase/grenade/step-2-wireframe.jpg" alt="2. 와이어프레임"></a></td>
    <td><b>2. 와이어프레임</b><br><br>모든 요소를 실제 크기와 실제 문구로 배치합니다. 순서, 빠진 것, 뺄 것을 그림 작업 전에 여기서 정합니다.<br><br><sub>요소 14개에 번호를 붙이고 하는 일을 한 줄씩 적었습니다.</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-3-concept.jpg"><img src="docs/showcase/grenade/step-3-concept.jpg" alt="3. 시안"></a></td>
    <td><b>3. 시안</b><br><br>겉모습이 아직 정해지지 않았을 때만 그립니다. 하나를 고른 뒤, 따를 것과 이미지 모델이 지어낸 것을 가립니다.<br><br><sub>AI로 생성한 시안입니다. 에셋으로 쓰지는 않습니다.</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-4-parts.jpg"><img src="docs/showcase/grenade/step-4-parts.jpg" alt="4. UI 에셋"></a></td>
    <td><b>4. UI 에셋</b><br><br>버튼, 탭, 판, 입력칸, 게이지, 배지, 아이콘 키를 한 번만 만들어 돌려 씁니다. 기본·올림·눌림·선택·비활성 상태까지 함께 만듭니다.<br><br><sub>유니티에서 렌더한 실제 부품입니다. 이 한 벌을 모든 화면에서 씁니다.</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-5-screen.jpg"><img src="docs/showcase/grenade/step-5-screen.jpg" alt="5. 화면 배치"></a></td>
    <td><b>5. 화면 배치</b><br><br>와이어프레임 자리에 에셋과 실제 데이터를 넣고, 돌아가는 게임에서 확인합니다.<br><br><sub>완성된 라커입니다. 배치가 2번 그대로입니다.</sub></td>
  </tr>
</table>

### 완성이라고 하기 전에 확인하는 것

- 가장 긴 이름, 가장 큰 숫자, 빈 목록, 꽉 찬 목록, 잠김·오류 상태
- 모든 버튼을 클릭과 게임패드로 눌러 보기, 모든 화면에서 빠져나갈 수 있는지
- 게임이 지원하는 모든 언어(글자가 긴 언어부터)
- 돌아가는 게임 캡처에서 잰 글자 높이와 대비
- 확인하지 *못한* 것도 목록으로 알려 줍니다

## 이렇게 말하면 이런 결과가 나옵니다

| 이렇게 말하면 | 이런 결과가 나옵니다 |
| --- | --- |
| "레벨업 화면 만들어 줘. 잘 만든 게임 캡처는 이거야." | HTML이나 게임 엔진에 끝까지 만든 화면, 그리고 캡처와 나란히 볼 수 있는 비교 페이지 |
| "완성된 상점 화면에 맞춰 로비를 개편해 줘." | 상점과 같은 버튼·판·색으로 새로 짠 로비 |
| "UI가 전부 싸구려 같아. 다 바꿔 줘." | 내 게임 화면에 그린 시안 세 가지. 하나를 고르면 한 화면을 먼저 완성하고 나머지로 넓힙니다 |
| "출시 전에 이 화면 점검해 줘." | 안 읽히는 글자, 잘린 글자, 패드로 못 가는 버튼 목록. 항목마다 잘라낸 그림이나 수치가 붙습니다 |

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

## 들어 있는 것

| 구성 | 쓰임새 |
| --- | --- |
| [`game-ux-ui-design`](.claude/skills/game-ux-ui-design/) 스킬 | 화면 설계, 개편, 점검. [와이어프레임과 에셋](.claude/skills/game-ux-ui-design/references/wireframe-and-parts.md), [게임 전체 개편](.claude/skills/game-ux-ui-design/references/overhaul.md), [시안](.claude/skills/game-ux-ui-design/references/concept-art.md), [상태와 움직임](.claude/skills/game-ux-ui-design/references/feel-and-states.md), [여러 언어](.claude/skills/game-ux-ui-design/references/text-and-localisation.md), [플랫폼별 글자 크기](.claude/skills/game-ux-ui-design/references/platform-numbers.md), [유니티 uGUI](.claude/skills/game-ux-ui-design/references/unity-ugui.md) 안내서가 들어 있습니다(영어) |
| [`game-ui-spec`](.claude/skills/game-ui-spec/) 스킬 | 화면이 나온 뒤의 명세 문서, 번호 붙은 상세 도면, 클릭 가능한 프로토타입, 엔진 뼈대 코드 |
| `ui-ref` 명령줄 도구 | 화면을 레퍼런스와 비교하고 글자를 재기 |

### 함께 들어 있는 도구

`compare`와 `measure`는 유니티·언리얼·고도에서 찍은 것을 포함해 어떤 스크린샷에도 쓸 수 있습니다.

| 명령 | 하는 일 |
| --- | --- |
| `ui-ref compare` | 내 화면과 참고 화면을 나란히 보여 줍니다. 흐리게, 흑백, 겹쳐 보기 지원 |
| `ui-ref measure` | 스크린샷 속 글자의 높이와 대비를 잽니다 |
| `ui-ref audit` | HTML 화면의 글자 크기, 대비, 잘린 글자, 포커스를 검사합니다. `--stress-text`는 번역으로 길어진 글자를 넣어 봅니다 |
| `ui-ref anchor` / `shot` | 화면마다 참고 화면을 보관하고, HTML 화면을 찍습니다 |

```text
$ ui-ref measure capture.png --box 390,246,106,36
Text #dedbcd on #2f6db5
Height: 18 px top to bottom
Contrast: 3.8:1 typical, 3.8:1 at the worst spot nearby
FAIL: contrast 3.8:1 is under 4.5:1
```

너무 작거나 흐린 글자를 찾는 도구입니다. 좋은 화면인지는 알려 주지 못하고, 복잡한 배경에서는 통과해도 눈으로 한 번
더 봐야 합니다.

## 더 보기

- 명세 문서와 엔진 뼈대 코드 설명서: [docs/spec-pipeline.ko.md](docs/spec-pipeline.ko.md)
- 근거 자료, 시험 결과, 한계: [docs/evidence.md](docs/evidence.md) (영어)
- 참고 화면은 직접 캡처하고, 다른 게임의 에셋을 내 게임에 넣어 출시하지 마세요. Game UI Database는 robots.txt로 AI
  에이전트를 막고 있어 `ui-ref collect`도 받지 않습니다.

## 라이선스

MIT — [LICENSE](LICENSE) 참고. Grenade Party 이미지는 © SillyToolValley이며 예시로 실은 것으로, MIT
라이선스에 포함되지 않습니다.

[변경 기록](CHANGELOG.md) · [기여 안내](CONTRIBUTING.md) · [보안 정책](SECURITY.md)
