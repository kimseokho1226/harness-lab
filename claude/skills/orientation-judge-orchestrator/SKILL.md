---
name: orientation-judge-orchestrator
description: 한국 풍수 양택 분석에서 건물 좌향(坐向)을 다중 추정·합의·자기검증으로 판정하는 오케스트레이터 스킬. 사용자가 좌향을 판정하거나 풍수 분석을 의뢰할 때, 단일 시각 추정에 의존해 ±45° 회전을 놓치는 오류를 막기 위해 사용한다. 위성사진 시각 분석, VWorld 건축물 윤곽, AI 비전 3개 추정값을 합의하고, analyze_fengshui의 메타 신호(천반 일치·분금·88향법)로 교차검증한 뒤 신뢰도 미달 시 인접 24산 재시도 루프를 돌린다. 트리거: "좌향 판정", "좌향 확정", "어느 좌향이 맞나", "풍수 분석 시작", "fengshui-report 스킬 진입 직전".
---

# orientation-judge-orchestrator (v0.3)

## 역할

건물 좌향 판정의 입구 스킬. fengshui-report 스킬이나 양택 분석을 시작하기 전에 좌향을 **다중 추정 → 합의 → 자기검증 → 필요 시 반복 루프**로 확정한다.

**v0.3부터 fengshui MCP v2.0.1+ 의 `judge_orientation` 도구를 호출하는 형태로 단순화되었다.** 서버가 vworld·ai_vision·consensus·cross-validation·evolution-loop 로직을 모두 내장하여, 클라이언트 측 책임은 visual-scout(위성사진 시각 추정)와 결과 검토로 압축된다.

## 버전 이력

- **v0.1** (초안): 다중 추정 + 합의 + cross-validator + evolution-loop 5계층 설계 (클라이언트 측)
- **v0.2** (실전 검증): 신화하니엘더마린 케이스 4가지 결함 발견 — 클라이언트 측 인코딩·파싱·동적 range 등 보정
- **v0.3** (근본 수정): fengshui MCP v2.0.1+ 에서 다음 두 가지를 서버 측 근본 수정. 클라이언트 우회 패치 모두 제거.
  - 응답 Content-Type 미들웨어로 `charset=utf-8` 자동 부여 → 모든 클라이언트의 mojibake 차단
  - `judge_orientation` 통합 도구 추가 → 좌표 한 번 입력으로 서버가 전체 워크플로우 자체 수행
- 자세한 회고: `evolution.md`

## 왜 필요한가

좌향 판정은 풍수 분석의 거의 모든 결과(국·12포태·88향법·구성수·현공 격국)를 좌우한다. 단일 시각 추정만으로는 ±45° 회전을 놓칠 수 있으며, 그 경우 결론이 "흉"→"대길"로 정반대로 뒤바뀐다. 본 하네스는 이를 시스템적으로 차단한다.

배경 사례: 창원시 진동면 신화하니엘더마린 분석 시 v1 초안에서 자좌오향(子坐午向)으로 잘못 판정하여 "흉"으로 결론냈으나, 사용자 직관으로 건좌손향(乾坐巽向)임이 드러나 "대길 왕산왕향"으로 정반대 결론이 나옴. fengshui MCP가 "천반 납수 경계 구간일 수 있습니다"라는 경고를 이미 출력했으나 분석가가 무시. 이 하네스는 그 경고 신호를 자동으로 포착·반응한다.

## 워크플로우 (v0.3 권장)

```
입력: (lon, lat) + 선택적 추정 파구
   │
   ▼
[A] visual-scout         (위성사진 시각 분석 — 클라이언트 LLM)
   │  → visual_sitting_name 산출
   ▼
[B] fengshui:judge_orientation  (서버 측 통합 도구)
   │  서버가 내부에서 자동 수행:
   │    - VWorld 건축물 윤곽 좌향 추정
   │    - Gemini AI 비전 좌향 추정
   │    - 클라이언트 시각 추정과 합의
   │    - 후보별 analyze_fengshui + 5종 메타 신호 cross-validation
   │    - 신뢰도 산출
   │
   ▼
응답: structuredContent
  { sitting_name, sitting_degree, confidence, verdict, audit_trail, ... }
   │
   ▼
verdict 분기:
  • FINAL          → fengshui-report에 인계
  • human-review   → 사용자에게 후보 제시
  • nageong-required → 보고서에 "나경 실측 필수" 명시 후 진행 또는 중단
```

## 워크플로우 (v0.2 레거시 — fengshui MCP < v2.0.1)

`judge_orientation` 도구 없는 구버전 서버 환경에서만 사용. agents/ 하위의 6개 에이전트를 클라이언트가 직접 조율.

## 호출 형식

이 스킬은 다음 3가지 모드로 동작한다.

1. **standalone**: 좌향만 판정 후 결과 반환
2. **pre-report**: fengshui-report 스킬 진입 직전 좌향 사전 확정
3. **audit**: 이미 결정된 좌향을 검증 (회의/감수 모드)

## Agent 목록

각 Agent의 책임·입출력·금기는 `agents/` 하위 파일 참조.

- `agents/visual-scout.md` — Claude의 위성사진 직접 관찰
- `agents/vworld-surveyor.md` — VWorld 건축물 윤곽 API
- `agents/ai-vision-checker.md` — Gemini AI 비전
- `agents/consensus-judge.md` — 3안 합의 판정
- `agents/cross-validator.md` — analyze_fengshui 메타 신호 점검
- `agents/evolution-loop.md` — 신뢰도 미달 시 인접 후보 재검증

## 신뢰도 임계값

| 단계 | 신뢰도 기준 | 다음 행동 |
|---|---|---|
| 0.95 이상 | 최상 | FINAL, 보고서에 "다중 합의·교차검증 완료" 명시 |
| 0.85 ~ 0.94 | 통과 | FINAL |
| 0.60 ~ 0.84 | 의심 | evolution-loop로 인접 후보 재검증 |
| 0.60 미만 | 실패 | 사람 확인 요청 |

## 핵심 검증 신호 (cross-validator 필독)

`analyze_fengshui` 응답에서 다음 신호를 반드시 파싱한다.

| 신호 | 의미 | 신뢰도 기여 |
|---|---|---|
| 천반 납수 vs 지반 포태 **일치** | 좌향 정밀도 높음 | +0.20 |
| 천반 납수 vs 지반 포태 **불일치 + "경계 구간"** | 좌향 의심 | -0.30 |
| 분금 **주보/화갱** | 길격 분금 부합 | +0.10 |
| 분금 **공망/대공망/소공망** | 흉격 분금 — 좌향 의심 | -0.20 |
| 88향법 **정생/정왕/정양/정묘** | 정통 향법 부합 | +0.15 |
| 88향법 **해당없음 + 12포태 흉** | 길격 불부합 | -0.05 |
| 좌향이 24산 **경계 ±2.5° 안** | 측정 정밀도 의심 | -0.15 |

신뢰도 = 0.5 (기준선) + 위 시그널 합산

## Orchestrator 흐름

`orchestrator.md` 참조. 핵심 의사결정 트리 포함.

## 테스트

- `tests/test_01_normal.md` — 정상 케이스 (좌향이 24산 중앙에 정확히 위치)
- `tests/test_02_boundary.md` — 경계 케이스 (24산 경계 부근)
- `tests/test_03_rotation_failure.md` — ±45° 회전 누락 사례 (신화하니엘더마린)

## Evolution

`evolution.md` 참조. 실행 결과 회고 + 임계값 튜닝 기록.

## 사용 예 (LLM에게)

```
사용자: 창원시 마산합포구 진동면 동촌길 185 풍수 분석해줘

LLM (이 스킬 사용):
1. 좌표 조회 (land MCP search_address)
2. orientation-judge-orchestrator 진입
3. Phase A: 3개 추정값 수집 (병렬)
4. Phase D: consensus 판정
5. Phase E: cross-validator 점검
6. 신뢰도 ≥0.85 → FINAL 좌향 확정
7. 그 좌향으로 fengshui-report 스킬에 인계
```

## 사용하지 말아야 할 때

- 음택(묘지) 풍수: 음택은 입수룡 판정이 더 중요. 본 스킬은 양택용.
- 단일 시각 확인만 필요한 경우: 그냥 `fengshui:get_satellite_with_luopan` 직접 사용.
- 이미 나경 실측 좌향이 있는 경우: 실측값을 신뢰하고 본 스킬 우회.

## 의존성

- `fengshui` MCP 서버 (`get_satellite_with_luopan`, `analyze_fengshui`, `analyze_building_orientation`, `analyze_with_ai_vision`, `compare_nearby_directions`)
- `land` MCP 서버 (좌표 조회)
- Claude의 시각 처리 능력 (위성사진 관찰)
