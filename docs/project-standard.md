# Project Standard

이 문서는 `Universal Harness Lab`을 여러 프로젝트에 공통 적용할 때 쓰는 최소 표준 구조를 정리한다.

## 핵심 원칙

- 전역에는 공통 원칙과 템플릿만 둔다.
- 각 프로젝트에는 `docs/harness` 같은 얇은 운영판만 둔다.
- Claude, Codex, 다른 도구를 번갈아 써도 같은 문서를 먼저 읽고 같은 문서를 갱신한다.
- 큰 작업은 `work brief`로 시작하고, 끝나면 `handoff`와 `session log`를 남긴다.

## 권장 2층 구조

### 1. 전역 공통판

- 위치 예시:
  - `C:\Users\kimseokho\universal-harness-lab`
  - `C:\Users\kimseokho\.codex\skills\harness-lab`

역할:
- 하네스 개념
- 공통 코어 모델
- 플랫폼별 설치/사용법
- 표준 템플릿
- 예시 하네스

### 2. 프로젝트 로컬판

각 프로젝트에는 아래 정도만 두면 된다.

```text
docs/
  harness/
    README.md
    current-work.md
    handoff.md
    backlog.md
    decisions.md
    work-briefs/
    sessions/
```

역할:
- `README.md`: 이 프로젝트에서 하네스를 어떻게 적용하는지
- `current-work.md`: 지금 진행 중인 일
- `handoff.md`: 다음 작업자 인수인계
- `backlog.md`: 앞으로 할 일
- `decisions.md`: 왜 그렇게 정했는지
- `work-briefs/`: 작업 시작 전 브리프
- `sessions/`: 날짜별 작업 기록

## 프로젝트 시작 규칙

어느 프로젝트든 시작 순서를 통일한다.

1. 프로젝트 `README.md`
2. `docs/harness/README.md`
3. `docs/harness/current-work.md`
4. `docs/harness/handoff.md`
5. 프로젝트별 핵심 설계 문서

## 작업 운영 규칙

### 시작할 때

1. `current-work.md` 읽기
2. `handoff.md` 읽기
3. 필요한 경우 `decisions.md` 읽기
4. 작업이 크면 `work brief` 작성

### 작업 중

1. 지금 어떤 층을 고치는지 정한다
2. 필요한 테스트 기준을 먼저 잡는다
3. 변경 범위를 벗어나지 않는다

### 끝날 때

1. `sessions/날짜-도구명.md` 기록
2. `current-work.md` 갱신
3. `handoff.md` 갱신

## 하네스 종류 예시

프로젝트 성격이 달라도 틀은 같다. 바뀌는 것은 하네스 종류다.

- 코드 프로젝트:
  - 기능 추가 하네스
  - 버그 수정 하네스
  - 배포 점검 하네스
- 사주/통변 프로젝트:
  - 통변 품질 개선 하네스
  - 사례 수집 하네스
  - 규칙 검증 하네스
- 문서 프로젝트:
  - 자료 조사 하네스
  - 초안 작성 하네스
  - 검토/교정 하네스
- 데이터 프로젝트:
  - 수집 하네스
  - 정제 하네스
  - 분석 하네스
  - 시각화 하네스

## 가장 중요한 기준

여러 프로젝트에서 공통으로 성공하려면 아래 네 가지가 꼭 있어야 한다.

- 같은 시작 순서
- 같은 handoff 방식
- 같은 brief 방식
- 같은 실패 태깅 방식

한 줄 요약:
- 전역은 `원칙과 템플릿`
- 프로젝트는 `현재 상태와 기록`
