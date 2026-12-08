# 진행 현황

_마지막 갱신: 2026-12-08 (Claude)_

## 현재 빌드

- 파일: `game/tiny_dungeon_claude_edition.html` (960×540, 단일 HTML)
- 조작: A/D·방향키 이동, W/Space/↑ 점프, Z 공격 (잽→크로스→훅 3연타), X 스킬, P 일시정지, 모바일 터치 버튼
- 캐릭터 2명 구현
  - **격투가**: 기술 Dash Strike, 유물 슬롯 10
  - **기사**: 격투가 색 변형 그림 + Shockwave 임시 기술 (전투 방식 미정), 유물 슬롯 9
- 유물 9종 (Glass Core, Ice Pack, Leech Charm, Long Wraps, Spiked Glove, Static Knuckles, Swift Boots, Thorn Armor, Tiny Heart). 방 클리어마다 3개 중 1개 선택, 가득 차면 교체
- 데이터 표 `CHARS`, `RELICS`, `MON`에 한 줄 추가로 캐릭터/유물/몬스터 확장. 슬롯 수는 `CHARS`의 `slots` 값
- 유물 교체 화면 스크린샷: [screenshot_relic_replace.png](screenshot_relic_replace.png)

## 최근 변경

- 2026-12-08: 격투가 사망 5프레임 반영 (별도 띠 `death_row.png`, 칸 가로 160). 약 0.6초 동안 비틀거림 → 쓰러짐 후 마지막 그림 유지. 기존의 몸통 회전 연출은 제거, 공중에서 죽으면 바닥까지 떨어짐. 기사 색 변형본 추가, 기사 색 변환에서 피부색은 건드리지 않게 개선. 원본은 `art/incoming/boxer_death_5frames_chatgpt.png`

- 2026-12-08: 격투가 피격 2프레임 반영 (시트 5행, 프레임 20–21). 맞은 직후 0.15초는 고개가 뒤로 젖혀지는 그림(21), 이어서 0.15초는 가드를 다시 올리는 그림(20). 기존의 몸통 회전 연출은 빼고 약한 뒤로 밀림만 남김. 기사 시트에도 색 변형본 추가. 원본은 `art/incoming/boxer_hit_2frames_chatgpt.png`

- 2026-12-08: 캐릭터 이름 Boxer → 격투가, Guardian → 기사. 유물 슬롯 3 → 기본 9, 격투가 10
- 2026-12-08: GitHub 공용 작업 공간 세팅 (이 저장소)

## 알려진 문제

- **아직 실제로 플레이 테스트를 하지 않았음.** 조작감 확인이 가장 먼저 필요
- 유물이 9종뿐이라 슬롯 9칸이면 9방 뒤 전부 모여 교체 화면이 안 나옴 (이후 HP+1로 대체). 유물 추가는 설정상 미정이라 보류
- 훅 그림이 기존 그림보다 윤곽선이 굵음
- 피격 그림은 앞에서 맞는 자세 하나뿐이라 뒤에서 맞아도 뒤로 젖혀짐
- 기사 색 변형 피격·사망 그림은 입 주변, 손 일부 색이 살짝 어긋남 (기사 전용 시트가 나오면 교체)
- 마녀, 구미호, 드래곤 소녀 미구현

## 다음 할 일 (우선순위)

1. 새 프레임 받기: ~~피격 2~~, ~~사망 5~~ (완료), 대시 3, 착지 2 → [CHATGPT_REQUESTS.md](CHATGPT_REQUESTS.md)
2. 기사 전용 시트 (기사 전투 방식이 정해진 뒤)
3. 캐릭터 2배 크기 이후 점프 높이, 적 속도 재조정
4. 코드 검토 보고서의 미결 질문 (유물 기획, 충돌 정책 등)
5. 필요하면 Godot 프로젝트로 재이식

## 사람이 정해야 할 것

- 유물 목록 확장 여부 (슬롯 9칸을 채울 만큼)
- 기사의 전투 방식 (전용 시트 그리기 전에 필요)
- 나머지 캐릭터 구현 순서

## 참고 링크 (Claude 쪽, 로그인 필요)

- 게임 아티팩트: https://claude.ai/artifact/GAmhRMSdRm3v6Wg6d48FBY
- 코드 검토 보고서: https://claude.ai/artifact/Yc2i44g8x1XcwqZmYj85GX
