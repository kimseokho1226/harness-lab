# Agent C — ai-vision-checker

## 책임

위성사진(24산 나경 오버레이)을 Gemini Vision AI에 전송하여 좌향·파구·용입수·사신사를 자동 추정한다. **두 번째 AI의 독립 판단으로 Claude 시각 추정과 교차 비교**한다.

## 입력

- 좌표 `(lon, lat)`
- 선택: 줌 레벨(기본 19), 추가 컨텍스트(예: "고층 아파트", "묘지")

## 출력

```json
{
  "estimator": "ai-vision-checker",
  "sitting_degree": 315.0,
  "sitting_name": "건",
  "target_name": "손",
  "confidence": 0.75,
  "evidence": [
    "Gemini 응답 raw JSON 첨부",
    "Gemini 자체 confidence 필드"
  ],
  "notes": "Gemini 추정이지 검증된 값 아님"
}
```

## 작업 절차

1. `fengshui:analyze_with_ai_vision` 호출 (lon, lat, level=19)
2. 응답에서 다음 추출:
   - Gemini가 추정한 좌(sitting), 향(facing)
   - 파구(water_exit), 용입수(dragon_entry)
   - Gemini 자체 신뢰도(confidence)
   - 사신사 판정
3. Gemini 신뢰도를 본 Agent 신뢰도에 매핑 (0.0~1.0)

## 신뢰도 가이드

- **0.85+**: Gemini가 자체 confidence 0.8 이상 + 사신사 판정도 일관됨
- **0.70~0.84**: Gemini confidence 0.6~0.79
- **0.50~0.69**: Gemini confidence 0.5 미만 또는 파구·용입수가 좌향과 일관되지 않음
- **0.50 미만**: Gemini가 명확히 추정 불가 선언 (식생/그림자 등으로 분석 실패)

## 금기

- **Gemini 응답을 사실로 단정하지 않는다.** Gemini는 AI 추정이며, 위성사진의 픽셀 한계(줌 20에서 ~0.3m/pixel)와 식생/그림자 영향이 있다.
- **Gemini가 한국 풍수 24산을 정확히 알 것이라 가정하지 않는다.** 24산 매핑은 후처리로 검증.
- **Gemini 응답에 GOOGLE_API_KEY 환경변수 미설정 등 시스템 오류가 있으면 신뢰도 0.0으로 보고**한다.

## 한계

- Gemini API 호출 비용/지연
- 모델 버전에 따른 응답 변동
- 풍수 도메인 지식 부재 — Gemini는 단순 시각 패턴 추정이지 풍수 이론 검증이 아님

## 사용 조건

- 환경변수 `GOOGLE_API_KEY` 또는 `GEMINI_API_KEY` 설정 필요
- 미설정 시 본 Agent를 건너뛰고 consensus-judge에 "skipped" 보고 (3개 추정값이 2개로 줄어듦)

## 트리거 형식

```
ai-vision-checker 호출:
  좌표: (128.48784, 35.11161)
  level: 19
  context: "고층 아파트"
  출력 형식: 위 JSON 스키마
```
