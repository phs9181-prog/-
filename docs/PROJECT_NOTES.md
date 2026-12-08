> 이 문서는 Godot 이식 직후 남긴 작업 노트입니다. 최신 현황은 [STATUS.md](STATUS.md)를 보세요. (캐릭터 이름과 슬롯 수는 이후 바뀜)

# 렘넌츠 (원래 이름 Tiny Dungeon: Claude Edition) - 진행 상황 노트

## 파일
- tiny_dungeon_claude_edition.html : 현재 게임 (단일 HTML, 스프라이트 base64 내장)
- sprite_boxer.png / sprite_guardian.png : 정리된 스프라이트 시트 (훅 행 포함 버전은 *_with_hook.png)
- sprite_boxer_with_hook.png, sprite_guardian_with_hook.png : 현재 게임에 쓰는 시트 (448x900, 칸 112x150, 6행: 5행이 피격)
- hook_row.png : 훅 4프레임 (ChatGPT 생성본을 정리한 것)
- 원본: tiny_dungeon_godot_v1_4_fullscreen_combat_polish.zip (Godot 프로젝트)
- 코드 검토 보고서(Claude Doc): https://claude.ai/artifact/Yc2i44g8x1XcwqZmYj85GX
- 게임 아티팩트: https://claude.ai/artifact/GAmhRMSdRm3v6Wg6d48FBY

## 스프라이트 시트 구조 (칸 112x150, 발 기준선 y=142, 발 중심 x=56)
- 행0 (0-3) 서 있기 - 원본이 반대 방향이라 코드에서 좌우 반전해 사용
- 행1 (4-7) 걷기 / 행2 (8-11) 점프 / 행3 (12-15) 복싱(잽, 크로스) / 행4 (16-19) 훅
- 프레임별 크기 보정: 코드의 SCL 테이블 (걷기 1.09~1.12, 공격 0.95~0.96 등)

## 게임 현황
- 조작: A/D·방향키 이동, W/Space/↑ 점프(높이 일정), Z 공격(3연타: 잽→크로스→훅), X 스킬, P 일시정지, 모바일 터치 버튼
- 캐릭터 2종: Boxer(Dash Strike), Guardian(Shockwave, Boxer 색 변경본)
- 유물 9종, 슬롯 3칸, 방 클리어마다 3택1, 가득 차면 교체
- 캐릭터·몬스터·문 2배 크기, 피격/사망 연출, 훅 전용 프레임 적용
- 단일 960x540 좌표계 (원본 Godot의 scale 2 좌표 불일치 문제 해결)
- 데이터 표(CHARS, RELICS, MON)에 한 줄 추가로 캐릭터/유물/몬스터 확장

## 미확인 / 한계
- 모든 변경은 실제 실행 확인을 못 함. 먼저 플레이해서 조작감 확인 필요
- 새 훅 그림은 윤곽선이 굵고 도트가 커서 기존 그림과 약간 다름
- Guardian은 색만 바꾼 변형. 체형이 다른 새 시트 필요

## 다음 할 일 (우선순위)
1. ChatGPT로 피격 2프레임, 사망 4~5프레임, 대시 3프레임, 착지 2프레임 생성 (초록 #00FF00 배경, 오른쪽 향함, 같은 칸 크기)
2. Guardian 전용 시트
3. 점프 높이/적 속도 재조정 (캐릭터 2배 이후)
4. 코드 검토 보고서의 미결 질문 (유물 기획, 충돌 정책 등)
5. 필요하면 Godot 프로젝트로 재이식
