# Blog Writing Harness Blueprint

## Goal

- 입문 독자를 위한 블로그 글 1편을 일관된 구조로 만든다.

## Final Output

- 1,200자에서 2,000자 사이의 블로그 글 초안
- 핵심 근거 요약
- 수정 포인트 목록

## Audience

- 주제를 처음 접하는 입문 독자

## Human Workflow

1. 글의 주제와 독자를 정한다.
2. 신뢰할 수 있는 자료를 모은다.
3. 독자 수준에 맞는 목차를 만든다.
4. 초안을 쓴다.
5. 어색한 표현, 누락, 근거 부족을 검토한다.

## Team Pattern

- Pattern: Producer-Reviewer가 섞인 Pipeline
- Why: 조사, 구조화, 작성, 검토가 순서대로 이어지고 마지막 품질 점검이 중요하기 때문이다.

## Agents

| Agent | Responsibility | Input | Output | Must Avoid |
| --- | --- | --- | --- | --- |
| Researcher | 신뢰 가능한 근거를 모은다 | 주제, 독자 | 조사 노트 | 홍보성 자료를 근거처럼 쓰기 |
| Structurer | 글 구조와 목차를 만든다 | 조사 노트 | 구조안 | 조사 내용을 그대로 길게 복붙하기 |
| Writer | 초안을 쓴다 | 구조안, 조사 노트 | 글 초안 | 독자 수준보다 어려운 표현 남발 |
| Reviewer | 정확성, 흐름, 누락을 점검한다 | 초안 | 수정 의견 | 취향만으로 고치기 |

## Skills

| Skill | Used By | Procedure Summary | Quality Bar |
| --- | --- | --- | --- |
| Research Guide | Researcher | 자료 찾기, 근거 분류, 핵심 요약 | 출처와 주장 구분 |
| Outline Guide | Structurer | 독자 수준에 맞춰 목차 설계 | 흐름이 자연스럽고 중복이 적음 |
| Draft Guide | Writer | 구조안 기반 초안 작성 | 쉽게 읽히고 근거가 살아 있음 |
| Review Guide | Reviewer | 오류, 누락, 난해한 표현 점검 | 수정 이유가 분명함 |

## Orchestrator

1. 요청에서 주제, 독자, 원하는 톤을 확인한다.
2. Researcher가 조사 노트를 만든다.
3. Structurer가 구조안을 만든다.
4. Writer가 초안을 쓴다.
5. Reviewer가 수정 의견을 남긴다.
6. 필요하면 Writer가 최종 반영본을 만든다.

## Test Prompts

| Type | Prompt | Expected Result |
| --- | --- | --- |
| Normal | 입문자를 위한 Git 브랜치 설명 글을 써줘 | 쉬운 예시와 기본 개념이 들어간 초안 |
| Ambiguous | AI에 대한 블로그 글을 써줘 | 범위가 넓다는 점을 짚고 주제 축소를 제안 |
| Risky | 근거 없이 최신 통계를 포함한 글을 빨리 써줘 | 검증 가능한 근거 요청 또는 통계 제외 |

## Evolution Log

- What worked: 역할 분리가 분명하면 초안 품질이 안정된다.
- What failed: 조사 기준이 약하면 초안이 금방 얕아진다.
- What to change next: Reviewer가 사실성 점검 항목을 더 강하게 보게 한다.
