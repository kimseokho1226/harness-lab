# Agent F — evolution-loop

## 책임

cross-validator가 신뢰도 미달(<0.85)을 보고하면, **인접 ±2 24산 후보 모두를 cross-validator로 다시 돌려 가장 높은 신뢰도 후보를 선택**한다. 그래도 통과 안 되면 사람 확인을 요청한다.

## 입력

cross-validator에서 받은 의심 좌향 + 현재 신뢰도:

```json
{
  "current_sitting": "자",
  "current_score": 0.50,
  "water_name": "손",
  "build_year": 2019
}
```

## 출력

```json
{
  "best_candidate": {
    "sitting_name": "건",
    "validation_score": 0.95,
    "signals": { "...": "..." }
  },
  "all_candidates": [
    {"sitting": "신", "score": 0.40},
    {"sitting": "술", "score": 0.55},
    {"sitting": "건", "score": 0.95, "selected": true},
    {"sitting": "해", "score": 0.75},
    {"sitting": "임", "score": 0.50}
  ],
  "score_jump": 0.45,
  "next_action": "FINAL"
}
```

## 작업 절차

1. **range 동적 확장** (v0.2 핵심 개선):
   - 현재 신뢰도 ≥ 0.60: `range = 2` (5개 후보) — 미세 조정
   - 현재 신뢰도 < 0.60: `range = 8` (17개 후보) — ±45° 회전 정정 시도
2. `fengshui:compare_nearby_directions` 호출 (range 적용)
3. 각 후보에 대해 **cross-validator를 재호출**
4. 각 후보의 신뢰도 점수를 수집
5. **동점 처리** (v0.2): 최고 점수가 여러 후보에 동률로 나오면:
   - visual-scout 추정과 가장 가까운 후보 선택 (시각 입력이 진실에 가깝다는 가정)
   - 단, visual-scout 신뢰도 자체가 0.55 이하면 동점 후보 모두를 사람에게 제시

## 결정 로직

```
best = max(candidates, key=lambda c: c.validation_score)

if best.score >= 0.85:
    next_action = "FINAL"
    selected = best
elif best.score >= 0.60:
    # 가장 높은 후보도 0.85 미만 — 모호한 경계 케이스
    next_action = "human-review-with-top-candidate"
    selected = best  # 사람에게 제안
else:
    next_action = "human-review-blank"
    selected = None
```

## 신뢰도 점프 (score_jump) 의미

```
score_jump = best.score - current_score
```

- **0.30 이상**: 매우 큰 점프 → 원래 추정이 명백히 틀렸음을 의미. v1 오류 패턴.
- **0.10 ~ 0.29**: 중간 점프 → 인접 24산 중 더 정확한 후보 발견.
- **0.10 미만**: 작은 점프 → 원래 추정이 거의 맞았으나 미세 조정.

신뢰도 점프가 큰 경우 보고서에 명시: "초기 좌향 추정에서 N 단위 회전 발견, 정정 후 신뢰도 X→Y".

## 금기

- **무한 루프 방지**: 본 Agent는 단 1회 실행. 즉 인접 5개 후보를 검증하고 끝.
- **이미 인접 5개 후보 모두 신뢰도 0.85 미달이면 더 멀리 가지 않는다.** 그 시점에서 사람 확인 요청.
- **24산 12개 후보를 모두 시도하지 않는다.** 그건 무차별 탐색이고 풍수 분석이 아님. 인접 ±2(=5개)만이 합리적 범위.

## 비용 고려

- 인접 5개 후보 × analyze_fengshui = 5번의 MCP 호출
- 각 호출이 0.5~1초 가정 → 총 2.5~5초 추가 지연
- 매우 가치 있는 비용. v1처럼 흉/대길이 뒤바뀌는 결과를 막을 수 있음.

## 신화하니엘더마린 사례 적용

만약 cross-validator가 v1(자좌오향)에서 신뢰도 0.50을 보고하면:

```
compare_nearby_directions(estimated=0, range=2, water="손")
  → 후보: 해(330°), 임(345°), 자(0°), 계(15°), 축(30°)
  → 5개 모두 cross-validator로 보냄
  → 모두 0.85 미달 (이 부근 24산은 모두 子坐午向과 비슷한 흉 패턴)
  → 사람 확인 요청

vs.

만약 visual-scout 또는 vworld-surveyor가 처음부터 다른 좌향(예: 乾 315°)을 제시했다면:
  consensus-judge가 conflict 검출 → 본 evolution-loop가 양쪽 좌향(0° 부근과 315° 부근) 모두 검증
  → 乾 부근에서 신뢰도 0.95 발견
  → FINAL = 건좌손향
  → score_jump = 0.45 (대형 점프)
```

즉 본 Agent의 효용은 **consensus-judge에서 conflict가 검출되었을 때 가장 크다**. Full consensus 후 단순 미세 조정 시에도 사용된다.

## 트리거 형식

```
evolution-loop 호출:
  current: {sitting: 자, score: 0.50}
  파구: 손
  build_year: 2019
  탐색 범위: ±2 24산 (5개 후보)
  최대 반복: 1회
  출력 형식: 위 JSON 스키마
```
