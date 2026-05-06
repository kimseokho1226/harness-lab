# Export Targets

이 문서는 하나의 공통 하네스 원본을 어떤 방식으로 내보낼 수 있는지 설명한다.

## 1. Docs Export

목적:

- 사람이 읽고 이해하는 설계도
- 팀 합의와 검토
- 빠른 교육용 예시

보통 포함하는 것:

- 청사진 문서
- 역할표
- Skill 요약
- 테스트 프롬프트
- 개선 기록

## 2. Claude Code Export

목적:

- Claude Code 안에서 역할 분담형 하네스를 쓰기
- `.claude/agents`, `.claude/skills` 구조와 연결

보통 포함하는 것:

- Agent 파일
- Skill 파일
- Orchestrator Skill
- 사용 예시

## 3. CrewAI Export

목적:

- Python 기반 멀티에이전트 런타임으로 실행하기
- 코드와 설정 파일로 하네스를 자동화하기

보통 포함하는 것:

- 에이전트 정의
- 태스크 정의
- crew 조립 코드
- 실행 엔트리포인트

## 언제 무엇을 선택하나

| 상황 | 추천 export |
| --- | --- |
| 먼저 개념을 이해하고 싶다 | Docs |
| Claude 안에서 역할 분담을 쓰고 싶다 | Claude Code |
| 실제 Python 워크플로로 실행하고 싶다 | CrewAI |
| 여러 환경을 함께 준비하고 싶다 | Docs + Claude Code + CrewAI |

## 좋은 universal 하네스의 조건

- 같은 Goal이 export마다 유지된다.
- Agent 책임이 플랫폼마다 엉뚱하게 바뀌지 않는다.
- 테스트 프롬프트가 여러 export에 공통 기준으로 재사용된다.
- 개선 기록이 공통 원본에 다시 반영된다.
