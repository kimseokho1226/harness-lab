# Agent E — cross-validator

## 책임

합의된 좌향을 가지고 `analyze_fengshui`를 실행한 뒤, **응답에 포함된 메타 신호**(천반 납수 일치·분금·88향법 부합 등)로 좌향 자체의 신뢰도를 교차검증한다.

이 Agent가 **신화하니엘더마린 v1 오류를 사후에 잡아냈을 핵심 단계**다. v1에서 fengshui MCP가 이미 "천반 납수: 차이가 있어 경계 구간일 수 있습니다. 정밀 측정을 권장합니다"라는 경고를 출력했으나 분석가가 무시했다. 본 Agent는 그 경고를 자동으로 포착한다.

## 입력

consensus-judge가 결정한 합의 좌향 + 추정 파구:

```json
{
  "sitting_name": "건",
  "water_name": "손",
  "water_form": "직수",
  "build_year": 2019,
  "year": 2026
}
```

## 출력

```json
{
  "sitting_validated": "건",
  "validation_score": 0.92,
  "signals": {
    "tianpan_match": true,
    "fenjin": "주보",
    "method88_match": "정생향",
    "boundary_warning": false,
    "danjin_3pan_gua": "단궁연주삼반괘 중궁 성립",
    "geguk": "왕산왕향"
  },
  "next_action": "FINAL"
}
```

## 작업 절차

**v0.3 권장**: fengshui MCP v2.0.1+ 가 `judge_orientation` 도구로 본 cross-validator 로직을 서버 측 내장 수행한다. 클라이언트 측 cross-validator는 사실상 보조 역할 (서버 응답의 structuredContent 검증·표시용).

레거시 흐름 (v0.2 호환):
1. `fengshui:analyze_fengshui` 호출 (consensus 좌향 + 파구)
2. 응답 텍스트를 파싱하여 다음 신호 추출:

### 핵심 신호 5종

| 신호 | 파싱 키워드 | 가중치 |
|---|---|---|
| **천반 일치** | "지반과 일치" 또는 "지반 일치" | +0.20 |
| **천반 불일치** | "차이가 있어 경계 구간" | -0.30 |
| **분금 길격** | "주보(珠寶)", "화갱(火坑)이 아님" | +0.10 |
| **분금 흉격** | "공망", "대공망", "소공망" | -0.20 |
| **88향법 정통** | "정생향", "정왕향", "정양향", "정묘향", "차고소수" | +0.15 |
| **88향법 미해당** | "정향/변향에 해당하지 않아 기본 12포태법으로 판정" | -0.05 |
| **현공 길격** | "왕산왕향", "쌍성도향", "쌍성도좌", "부모삼반괘", "단궁연주삼반괘" | +0.15 |
| **현공 흉격** | "상산하수", "산향이격", "이오교가" | -0.15 |
| **좌향 경계 의심** | "분금" 응답에 "경계", "공망" 포함 | -0.10 |

### 점수 계산

```
base_score = consensus_confidence  (consensus-judge에서 받은 신뢰도)
for each signal in signals:
    base_score += signal.weight
clamped_score = max(0.0, min(1.0, base_score))
```

## 결정 로직

```
if clamped_score >= 0.85:
    next_action = "FINAL"
    return validated sitting
elif clamped_score >= 0.60:
    next_action = "evolution-loop"
    # 인접 ±2 24산을 모두 cross-validator로 재실행
else:
    next_action = "human-review"
```

## 금기

- **analyze_fengshui 점수만으로 좌향 신뢰도를 판단하지 않는다.** 점수는 길흉 평가지 좌향 정확도가 아니다. 좌향 정확도는 **메타 신호**(천반·분금·88향법·경계 신호)로만 판단.
- **88향법 미해당이라고 좌향 자체가 틀렸다고 결론짓지 않는다.** 미해당은 단순히 24산 조합이 88향법에 들지 않을 뿐, 좌향 자체는 정확할 수 있다.
- **"흉" 판정 결과를 좌향 오류로 오인하지 않는다.** 길흉 평가와 좌향 정확도는 독립 변수.

## 신화하니엘더마린 사례 적용

### v1 (子坐午向 + 巽 파구) — 본 Agent가 잡아냈을 결과:

```
signals:
  tianpan_match: false  (응답 텍스트: "차이가 있어 경계 구간일 수 있습니다")  → -0.30
  fenjin: 없음 (응답에 분금 항목 출력 안 됨)
  method88_match: 미해당  → -0.05
  geguk: 쌍성도향  → +0.15

base_score (가정): 0.70
final_score: 0.70 - 0.30 - 0.05 + 0.15 = 0.50

→ next_action = "evolution-loop" 또는 "human-review"
→ v1 오류 자동 검출!
```

### v2 (乾坐巽向 + 巽 파구) — 본 Agent의 통과 결과:

```
signals:
  tianpan_match: true   "천반 납수 결과가 지반과 일치"  → +0.20
  fenjin: 주보(珠寶)    "술산 3번 분금 [주보] 大吉"   → +0.10
  method88_match: 정생향                              → +0.15
  geguk: 왕산왕향                                    → +0.15
  danjin: 단궁연주삼반괘 중궁                          → +0.05 (보너스)

base_score: 0.70
final_score: 0.70 + 0.20 + 0.10 + 0.15 + 0.15 + 0.05 = 1.00 → clamped 1.00

→ next_action = "FINAL"
→ 신뢰도 만점
```

## 트리거 형식

```
cross-validator 호출:
  consensus_sitting: 건
  water: 손
  water_form: 직수
  build_year: 2019
  현재 신뢰도 기준선: 0.70 (consensus에서 인계)
  출력 형식: 위 JSON 스키마
```
