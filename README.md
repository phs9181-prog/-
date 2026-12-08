# 렘넌츠 (REMNANTS) — 클로드 버전 작업 공간

단일 HTML 2D 액션 로그라이트 **렘넌츠(가제)** 의 공용 작업 공간입니다.
코드는 Claude가, 스프라이트 그림은 ChatGPT가 맡고, 사람(박효상)이 둘 사이를 오가며 결정합니다.

> 원래 이름: Tiny Dungeon: Claude Edition (Godot 프로젝트에서 이식)

## 처음 읽는 분께 (ChatGPT 포함)

1. [docs/STATUS.md](docs/STATUS.md) — 지금 어디까지 왔는지, 다음 할 일
2. [docs/CHATGPT_REQUESTS.md](docs/CHATGPT_REQUESTS.md) — **ChatGPT가 그려야 할 그림 목록과 바로 붙여넣을 프롬프트**
3. [docs/DESIGN.md](docs/DESIGN.md) — 설정집 (세계관, 캐릭터 5명, 유물, 기획 유지 원칙)
4. [docs/SPRITE_SPEC.md](docs/SPRITE_SPEC.md) — 스프라이트 시트 규격 (칸 크기, 기준선, 배경색)

## 폴더 구조

| 경로 | 내용 |
|---|---|
| `game/tiny_dungeon_claude_edition.html` | 현재 게임. 브라우저로 열면 바로 실행 (스프라이트 base64 내장) |
| `art/sprites/` | 게임에 쓰는 정리된 스프라이트 시트 |
| `art/incoming/` | ChatGPT가 새로 만든 그림을 정리 전에 넣는 곳 |
| `docs/` | 설정집, 진행 현황, 요청 목록, 규격, 이전 작업 노트 |

## 작업 흐름

1. Claude가 `docs/CHATGPT_REQUESTS.md`에 필요한 그림과 프롬프트를 적습니다.
2. 사람이 프롬프트와 참고 시트(`art/sprites/sprite_boxer_with_hook.png`)를 ChatGPT에 줍니다.
3. ChatGPT가 만든 PNG를 `art/incoming/`에 올리거나 Claude에게 전달합니다.
4. Claude가 배경 제거, 칸 맞춤, 크기 보정 후 `art/sprites/`와 게임 HTML에 반영하고 `STATUS.md`를 갱신합니다.

## 규칙

- 설정은 [docs/DESIGN.md](docs/DESIGN.md)의 **기획 유지 원칙**을 따릅니다. 확정 설정은 바꾸지 않고, 미정은 미정으로 두고, 새 제안은 따로 표시합니다.
- 문서는 한국어로 씁니다.
