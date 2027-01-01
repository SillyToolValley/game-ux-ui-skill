# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · [中文](README.zh.md) · **한국어** · [日本語](README.ja.md)

마음에 드는 화면 하나를 Claude Code(또는 SKILL.md를 읽는 다른 AI 에이전트)에게 주면, 로비·HUD·상점·결과·설정까지
내 **게임** UI를 그 수준에 맞춰 만들어 주는 스킬입니다.

![방 목록과 고른 방, 장난감 같은 큰 버튼이 있는 게임 로비](docs/showcase/grenade/lobby.jpg)

*Claude가 이 스킬로 만든 로비입니다(HTML 한 장). 게임의 완성 화면 하나와 로비에 필요한 기능 목록을
주었습니다. 맵 그림은 임시 그림입니다.*

<p>
  <a href="docs/showcase/grenade/clubhouse.jpg"><img src="docs/showcase/grenade/clubhouse.jpg" width="32%" alt="부실 화면"></a>
  <a href="docs/showcase/grenade/training-center.jpg"><img src="docs/showcase/grenade/training-center.jpg" width="32%" alt="트레이닝 센터 화면"></a>
  <a href="docs/showcase/grenade/garage.jpg"><img src="docs/showcase/grenade/garage.jpg" width="32%" alt="차고 화면"></a>
</p>

*같은 모습으로 유니티에서 돌아가는 Grenade Party의 부실, 트레이닝 센터, 차고입니다. 이 화면들을 만들며 쓴 방식을
스킬로 정리했습니다.*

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

## 함께 들어 있는 도구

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

- 명세 문서, 와이어프레임, 엔진 뼈대 코드: [`game-ui-spec`](.claude/skills/game-ui-spec/) 스킬과
  [설명서](docs/spec-pipeline.ko.md)
- 근거 자료, 시험 결과, 한계: [docs/evidence.md](docs/evidence.md) (영어)
- 참고 화면은 직접 캡처하고, 다른 게임의 에셋을 내 게임에 넣어 출시하지 마세요. Game UI Database는 robots.txt로 AI
  에이전트를 막고 있어 `ui-ref collect`도 받지 않습니다.

## 라이선스

MIT — [LICENSE](LICENSE) 참고. Grenade Party 이미지는 © SillyToolValley이며 예시로 실은 것으로, MIT
라이선스에 포함되지 않습니다.

[변경 기록](CHANGELOG.md) · [기여 안내](CONTRIBUTING.md) · [보안 정책](SECURITY.md)
