# Agent D — consensus-judge

## 책임

visual-scout(A), vworld-surveyor(B), ai-vision-checker(C) 3개 추정값을 받아 **합의 좌향과 통합 신뢰도**를 판정한다.

## 입력

3개 Agent의 JSON 출력:

```json
[
  {"estimator": "visual-scout",       "sitting_degree": 315.0, "confidence": 0.65},
  {"estimator": "vworld-surveyor",    "sitting_degree": 318.0, "confidence": 0.80},
  {"estimator": "ai-vision-checker",  "sitting_degree": 312.0, "confidence": 0.75}
]
```

## 출력

```json
{
  "consensus_sitting_degree": 315.0,
  "consensus_sitting_name": "건",
  "consensus_target_name": "손",
  "agreement_level": "full",
  "raw_deviation_deg": 6.0,
  "weighted_confidence": 0.87,
  "dissent": [],
  "next_action": "cross-validator"
}
```

## 합의 판정 규칙

3개 추정값의 **각도 편차 최대값**을 측정 (가장 큰 도수 - 가장 작은 도수):

| 편차 | 합의 수준 | 처리 |
|---|---|---|
| **≤ 15°** | full (전원 일치) | 가중평균 채택, 신뢰도 +0.10 |
| 16° ~ 45° | partial (부분 일치) | 다수결 또는 중앙값 채택, 신뢰도 -0.05 |
| 46° 이상 | conflict (충돌) | 신뢰도 -0.20, dissent 기록, evolution-loop 권고 |

**가중평균 계산**:
```
weighted_avg = Σ(degree_i × confidence_i) / Σ(confidence_i)
```

**24산 매핑 시 주의**: 358° + 5° = 363° → 3°로 wrap-around 처리 (예: visual=358°, vworld=5° → 평균 ≈ 1.5° (子))

## 통합 신뢰도

```
weighted_confidence = (Σ conf_i × weight_i) / 3 + agreement_bonus
  - full 합의:    +0.10
  - partial 합의: -0.05
  - conflict:     -0.20
```

## 결정 로직

```
if weighted_confidence >= 0.85 and agreement_level == "full":
    next_action = "cross-validator"  # E로 진행
elif weighted_confidence >= 0.60:
    next_action = "cross-validator-then-evolution"  # E 후 F 가능
else:
    next_action = "human-review"  # 사람 확인 요청
```

## dissent 기록

3개 추정값 중 다른 둘과 30° 이상 떨어진 추정값이 있으면 `dissent` 배열에 그 estimator 이름과 사유를 기록한다. 본 정보는 보고서에 "AI 비전은 다른 좌향을 제시했으나 다수 합의 채택"식으로 명시될 수 있다.

## 금기

- **신뢰도 가중평균을 단순 산술평균과 혼동하지 않는다.** Confidence가 다르면 가중치도 달라야 함.
- **3개 추정값 중 1개가 명백한 outlier(45° 이상 차이)일 때 그것을 강제로 포함시키지 않는다.** 이 경우 outlier를 제외한 2개로 합의.
- **24산 경계에 정확히 걸린 경우(예: 도수 22.5° = 癸-丑 경계) 한 쪽을 임의 선택하지 않는다.** 양쪽 24산을 모두 cross-validator로 보내 둘 다 검증.

## 신화하니엘더마린 사례 적용 (이론상)

만약 본 하네스가 v1 시점에 가동되었다면:
- visual-scout (Claude 시각): 子坐午向 추정 (0°), confidence 0.55 ← 옥상이 거의 정사각형으로 보였기 때문
- vworld-surveyor: 乾坐巽向 추정 (315°), confidence 0.80 ← VWorld 폴리곤 객관적
- ai-vision-checker: 乾坐巽向 추정 (315°), confidence 0.75 ← Gemini도 도로 평행 인식

→ 편차 45° = **conflict** 발생!
→ neutral_action = "human-review" 또는 evolution-loop로 인접 후보 모두 검증
→ visual-scout의 子坐 신뢰도가 낮으므로 결국 乾坐로 합의 가능성 높음
→ **v1 오류 자동 검출**

## 출력 형식 (orchestrator로)

```yaml
consensus:
  sitting: 건(乾, 315°)
  target: 손(巽, 135°)
  agreement: full
  confidence: 0.87
  next: cross-validator
```
