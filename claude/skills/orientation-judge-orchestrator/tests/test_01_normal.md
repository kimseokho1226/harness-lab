# Test 01 — 정상 케이스

## 의도

좌향이 24산 중앙에 정확히 위치하고, 3개 추정값이 자연스럽게 합의하는 케이스. 본 하네스가 불필요한 evolution-loop 없이 빠르게 FINAL에 도달하는지 확인.

## 입력 (예시)

```
주소: 군산시 서수면 축동리 769-18
좌표: (126.866, 36.003)
대상: 단독주택, 좌향이 정확히 유좌묘향(酉坐卯向)
배경: 단순 직사각형 건물, 도로 정렬 명확
```

## 기대 동작

### Phase B

| Estimator | 기대 추정 | 신뢰도 |
|---|---|---|
| visual-scout | 유(270°) | 0.80 |
| vworld-surveyor | 유(270°) | 0.85 |
| ai-vision-checker | 유(270°) | 0.80 |

### Phase C

- 편차 ≤ 5° → **full 합의**
- weighted_confidence ≈ 0.92
- next: cross-validator

### Phase D

- 천반 일치, 분금 통상 등급, 88향법 부합/미부합
- validation_score ≈ 0.90~0.95
- next: FINAL

### Phase E

- 좌향: 유좌묘향
- 총 소요: 3~5초 (evolution-loop 미사용)

## 합격 기준

- 3개 추정값의 편차 ≤ 15°
- consensus full 합의
- cross-validator 신뢰도 ≥ 0.85
- evolution-loop 미사용
- 보고서에 "다중 합의 완료" 명시

## 불합격 기준

- 불필요한 evolution-loop 가동
- 신뢰도가 0.7 이하로 떨어짐 (정상 케이스에서 의심받음)
- FINAL 좌향이 24산에서 1단위 이상 어긋남
