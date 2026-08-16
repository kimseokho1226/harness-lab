# Evolution — 회고 및 개선 기록

## v0.1 (2026-05-14 초안) — 초기 설계

### 설계 배경

창원시 진동면 신화하니엘더마린 풍수 분석 v1에서 좌향을 자좌오향(子坐午向)으로 잘못 판정하여 "흉" 결론을 냈으나, 사용자 직관으로 건좌손향(乾坐巽向)임이 드러나 "대길 왕산왕향"으로 정반대로 뒤집힘. fengshui MCP는 v1 시점에 이미 "천반 납수: 차이가 있어 경계 구간일 수 있습니다"라는 명확한 경고를 출력했으나 분석가가 그 신호를 무시함.

### v0.1 핵심 설계

1. 다중 추정(3개) 합의: visual-scout + vworld-surveyor + ai-vision-checker
2. cross-validator: analyze_fengshui 메타 신호 7종 점검
3. evolution-loop: 인접 ±2 24산 재검증
4. 신뢰도 임계값 0.85

## v0.1 → v0.2 (2026-05-14 실전 검증 후 개선)

### 실전 검증에서 발견된 3가지 결함

신화하니엘더마린 케이스에 실제로 하네스를 적용하여 발견:

#### 결함 1: vworld-surveyor 신축 건물 데이터 미반영

- 좌표 (128.48784, 35.11161), 반경 150m까지 시도했으나 "건축물 폴리곤을 찾을 수 없음"
- 원인: 2019년 신축, VWorld 데이터 갱신 지연
- **영향**: 3개 추정 중 1개 실패. orchestrator의 fallback(2개로 합의)으로 처리됨
- **개선 v0.2**: 신축(<5년) 건물 케이스 명시 + fallback 자동 가동 (이미 orchestrator.md에 있음, 강조 보완)

#### 결함 2: ai-vision-checker 환경변수 누락

- `GOOGLE_API_KEY 또는 GEMINI_API_KEY 환경변수가 설정되지 않았습니다` 오류
- 원인: NSSM 서비스 환경변수에 미설정 (FENGSHUI_PUBLIC_URL_PREFIX는 추가했으나 GEMINI는 누락)
- **영향**: visual-scout 단독이 됨 (v1과 같은 단일 추정 상황 재현)
- **개선 v0.2**: 사용자에게 NSSM 환경변수 추가 안내 + ai-vision-checker.md의 "사용 조건" 절에 환경변수 사전 점검 명시

#### 결함 3: 한글 mojibake (가장 심각, 본질 수정 필요)

직접 실행 결과 두 시나리오 모두 5개 신호 전부 "신호 없음"으로 0.50 동점:

- **표면 증상**: cross-validator 파서가 한글 키워드 매칭 전부 실패
- **클라이언트 측 진단**: Python requests가 응답을 latin1로 잘못 디코딩 → 한글 키워드 `왕산왕향`/`정생향`/`주보` 등이 mojibake (`ì\\x82¼í\\x95©í\\x92\\x8dì\\x88\\x98`)
- **클라이언트 측 v0.2 임시 패치**: `response.encoding = 'utf-8'` 강제 명시 — 한 줄 우회
- **근본 원인 (사용자 지적)**: fengshui MCP 서버가 SSE 응답에 `Content-Type: text/event-stream` 만 보내고 `charset=utf-8`을 명시하지 않음. RFC 7231에 따라 text/* 는 charset 미지정 시 ISO-8859-1로 추정됨. 즉 **모든 클라이언트가 같은 mojibake 위험에 노출**되어 있던 상태.
- **v0.3 근본 수정**: fengshui MCP `src/index.ts`에 Express 미들웨어 추가 — `res.setHeader('Content-Type', 'text/...')` 호출 시 자동으로 `; charset=utf-8` 부여. 모든 클라이언트(Python·curl·fetch·기타)가 자동으로 정상 인코딩.
- **클라이언트 우회 패치 제거 가능**: 서버 측 근본 수정 후 v0.2의 `response.encoding = 'utf-8'`는 불필요 (서버가 charset을 명시하므로 클라이언트가 자동 감지).
- **검증 결과**: 인코딩 정상화 후
  - 자좌(v1): 신뢰도 0.45 — human-review (천반 경계 의심 -0.30 결정적)
  - 건좌(v2): 신뢰도 1.00 — FINAL ✓
  - **분리 점수 차이 +0.55** — 명확한 식별

#### 결함 4: evolution-loop range 부족 (추가 발견)

- 자좌(0°) 0.40에서 시작 시 인접 ±2(5개)는 모두 자좌 부근 → 건좌(315°)는 도달 불가
- **개선 v0.2**: 신뢰도 < 0.60일 때 range=8(17개)로 동적 확장 — `evolution-loop.md` 작업 절차 1번에 반영

#### 결함 5: 동점 후보 발생 (추가 발견)

- range=8로 확장 시 신뢰도 1.00 후보가 다수 (경, 辛, 건, 임, 계, 갑, 을 등)
- 원인: 같은 파구(손)와 결합 시 여러 좌향이 정통 격에 부합. 시각 정보 없이는 자동 선택 불가.
- **개선 v0.2**: visual-scout 매뉴얼에 단서 우선순위 명시 — (나)(다) > (가)(라). 옥상이 정사각형이면 단서 (가) 무효 처리. v1 오류의 직접 원인 차단.
- **잔여 한계**: visual-scout가 여전히 모호할 때는 동점 후보 모두를 사람에게 제시.

### v0.2 검증 시뮬레이션 결과

신화하니엘더마린 케이스에서:

| 시나리오 | 결과 |
|---|---|
| visual-scout가 v0.2 단서 우선순위 적용 → 건좌(315°) 추정 | cross-validator 1.00 → FINAL (자동 정답) |
| visual-scout가 v1처럼 자좌(0°) 추정 | cross-validator 0.40 → evolution-loop range=8 가동 → 1.00 후보 다수 발견 → visual-scout 의심 신호 → 사람 확인 요청 (안전 정지) |

**결론**: 본 하네스는 v1처럼 묵묵히 잘못된 결과를 내는 일을 차단한다. 정답에 자동 도달하거나, 안 되면 사람 확인 요청으로 멈춘다.

## v0.2 → v0.3 (2026-05-14, fengshui MCP 본질 수정 반영)

### 본질 인식 전환

사용자 지적: "엠씨피 서버를 수정하는 것 아니냐"

v0.1/v0.2는 모두 **클라이언트(Claude) 측 우회 패치**였다. 진짜 문제는 fengshui MCP 서버 자체에 있었다.

- **표면**: 좌향이 자꾸 틀린다
- **클라이언트 측 진단**: 시각 추정 단일 의존, 정규식 파서 깨짐, evolution-loop range 부족
- **실제 근본 원인**: 
  1. MCP 서버가 SSE 응답에 charset을 명시하지 않아 일부 클라이언트에서 mojibake
  2. MCP 서버가 좌향 판정용 통합 도구를 제공하지 않아 클라이언트가 매번 6단계 워크플로우 직접 조율
  3. 클라이언트 측 정규식 파싱 의존 (한글 텍스트 파싱은 깨지기 쉬움)

### v0.3 fengshui MCP 본질 수정 (v2.0.1)

#### 수정 1: charset=utf-8 자동 미들웨어 (`src/index.ts`)

Express 미들웨어로 `res.setHeader('Content-Type', 'text/...')` 호출을 가로채 자동으로 `; charset=utf-8` 부여. 모든 클라이언트(Python requests, curl, fetch, 다른 MCP 클라이언트)가 자동으로 정상 인코딩.

#### 수정 2: judge_orientation 통합 도구 (`src/handlers/judge_orientation.ts`)

좌표 한 번 입력으로 서버가 내부에서 자동 처리:
- VWorld 건축물 윤곽 좌향 추정
- Gemini AI 비전 좌향 추정
- 클라이언트(LLM) 시각 추정과 합의
- 후보별 analyze_fengshui + 5종 메타 신호 cross-validation
- 신뢰도 산출 + verdict (FINAL / human-review / nageong-required)

응답은 `structuredContent`로 구조화된 객체. 클라이언트는 한글 정규식 파싱 불필요.

### v0.3 클라이언트 측 변화

| 항목 | v0.2 | v0.3 |
|------|------|------|
| 클라이언트가 알아야 할 에이전트 수 | 6명 (visual + vworld + ai_vision + consensus + cross-validator + evolution-loop) | 2명 (visual-scout + judge_orientation 호출자) |
| 클라이언트 측 인코딩 우회 | 필요 (`response.encoding='utf-8'`) | 불필요 (서버가 charset 명시) |
| 클라이언트 측 정규식 파싱 | 필요 (텍스트 응답 파싱) | 불필요 (structuredContent 직접 사용) |
| 다른 클라이언트(ChatGPT 등) 혜택 | 없음 (Claude 스킬에 묶임) | 자동 혜택 (서버가 처리) |

### 모든 클라이언트가 자동 혜택받는 사실

본 수정으로 다음 클라이언트들이 동시에 좌향 판정 자동화를 사용할 수 있게 됨:
- claude.ai (이 대화)
- ChatGPT (MCP 커넥터)
- Claude Code
- Cursor·기타 MCP 지원 에이전트
- 직접 HTTP 호출하는 어떤 도구도

### 잔여 가치

orientation-judge-orchestrator 스킬은 v0.3에서도 유지될 가치가 있다:
- visual-scout 에이전트의 4단서 우선순위 가이드 (LLM이 위성사진 볼 때의 직관 지침)
- judge_orientation 응답을 어떻게 해석할지 (verdict 분기, audit_trail 표시)
- v2.0.1 미만 구버전 서버 환경 fallback
- 다른 도메인(음택·상가·공장)으로 확장할 때의 패턴 참조

## 실 사례 검증 기록

| 사례 | 정답 좌향 | 하네스 v0.1 결과 | 하네스 v0.2 결과 | 비고 |
|---|---|---|---|---|
| 신화하니엘더마린 (창원시 진동면) | 건좌손향 | 파서 깨짐, 작동 불가 | visual-scout 정확 시 FINAL 자동 도달 / visual-scout 오류 시 안전 정지 | v0.2 검증 |
 
