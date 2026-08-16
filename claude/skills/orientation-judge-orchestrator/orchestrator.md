# Orchestrator — orientation-judge

## 작업 순서

```
Phase A. 좌표 수집
  └─ land MCP search_address 또는 사용자 입력

Phase B. 3개 추정 (병렬 또는 순차)
  ├─ visual-scout       (사용자 조회: 위성사진 3장 시각 분석)
  ├─ vworld-surveyor    (analyze_building_orientation)
  └─ ai-vision-checker  (analyze_with_ai_vision) [선택]

Phase C. 합의 판정
  └─ consensus-judge
     → 통합 좌향 + 통합 신뢰도

Phase D. 자기검증
  └─ cross-validator (analyze_fengshui + 메타 신호)
     → 신뢰도 ≥ 0.85? 
        ├─ 예 → Phase E (FINAL)
        └─ 아니오 → Phase F (evolution-loop)

Phase E. FINAL
  └─ 결정된 좌향을 호출자(fengshui-report 등)에 인계

Phase F. evolution-loop
  └─ 인접 ±2 24산 재검증 → 최고 신뢰도 후보 선택
     → 0.85 이상 → FINAL
     → 0.60~0.84 → 사람에게 제안 (top candidate 포함)
     → 0.60 미만 → 사람에게 빈 제안 (좌향 미확정)
```

## 전달물 (Phase별)

| Phase | 입력 | 출력 |
|---|---|---|
| A | 주소 | 좌표 (lon, lat) |
| B | 좌표 | 3개 추정 JSON |
| C | 3개 추정 | 통합 좌향 + 통합 신뢰도 |
| D | 합의 좌향 + 파구 | validation_score + signals |
| E | FINAL 좌향 | 호출자에 인계 |
| F | 의심 좌향 | best_candidate + score_jump |

## 실패 시 대응

| 실패 시나리오 | 처리 |
|---|---|
| land MCP가 좌표 못 찾음 | 사용자에 정확한 주소 재입력 요청 |
| analyze_building_orientation 응답 없음 (VWorld API 다운) | vworld-surveyor를 건너뛰고 2개 추정으로 합의 (visual + ai_vision) |
| analyze_with_ai_vision GOOGLE_API_KEY 미설정 | ai-vision-checker 건너뛰기, 2개로 합의 (visual + vworld) |
| 3개 모두 실패 (드물지만) | 즉시 사람 확인 요청, 좌향 판정 보류 |
| consensus-judge conflict (편차 ≥ 46°) | evolution-loop를 즉시 가동 (cross-validator 건너뛰지 않음) |
| evolution-loop 후에도 0.85 미달 | 보고서에 "신뢰도 0.XX, 나경 실측 강력 권장" 명시하고 FINAL 처리 |

## 핵심 게이트웨이

**Gate 1 (Phase C)**: 3개 추정의 편차가 46° 이상이면 conflict 알람.
- 이건 v1 같은 ±45° 회전 누락의 명확한 신호.
- 즉시 evolution-loop 가동.

**Gate 2 (Phase D)**: cross-validator의 천반 일치 신호.
- 천반 = 지반 일치 → 좌향 신뢰도 +0.20
- 천반 ≠ 지반, "경계 구간 의심" 출력 → 좌향 신뢰도 -0.30
- 이 단일 신호가 v1 분석 시 이미 출력되었으나 분석가가 무시함. 본 Orchestrator는 자동 포착.

**Gate 3 (Phase F)**: evolution-loop에서 신뢰도 점프 0.30 이상이면 보고서에 "초기 추정 오류 정정됨" 명시.

## 보고서 인계 형식

FINAL 단계에서 fengshui-report 스킬에 다음 메타데이터를 인계한다:

```yaml
orientation_judge_result:
  sitting: 건(乾, 315°)
  target: 손(巽, 135°)
  consensus_confidence: 0.87
  validation_score: 1.00
  agreement_level: full
  signals:
    tianpan_match: true
    fenjin: 주보
    method88: 정생향
    geguk: 왕산왕향
  evolution_used: false
  audit_trail:
    - "visual-scout: 건(315°) conf 0.70"
    - "vworld-surveyor: 건(318°) conf 0.80"
    - "ai-vision-checker: 건(312°) conf 0.75"
    - "consensus: 편차 6°, full 합의"
    - "cross-validator: 천반 일치, 분금 주보, 88향법 정생향 → 신뢰도 1.00"
  nageong_실측_권장: false
```

이 메타데이터는 보고서 §3 "좌향·파구 판별"에 자동 첨부된다.

## 신뢰도 미달 시 보고서 명시 문구

```
※ 본 좌향은 다중 추정 합의·교차검증을 거쳤으나 최종 신뢰도가 0.XX로 임계값 0.85에 미달합니다.
   현장 나경 실측을 강력히 권장합니다.
   본 분석 결과는 추정 좌향 기준이며, 실측 후 결론이 달라질 수 있습니다.
```

## 호출자 책임

호출자(fengshui-report 등)는 다음을 약속해야 한다:
1. 본 Orchestrator의 FINAL 결과를 그대로 사용 (좌향 재추측 금지)
2. audit_trail을 보고서에 첨부 가능 (투명성)
3. 신뢰도 < 0.85 시 위 명시 문구 의무 포함
