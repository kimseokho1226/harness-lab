# Universal Core Model

이 문서는 `Universal Harness Lab` 프로젝트가 어떤 공통 설계 원본을 기준으로 여러 플랫폼 export를 만드는지 설명한다.

## 핵심 생각

하네스를 바로 특정 플랫폼 파일로 만들기 전에, 먼저 플랫폼에 독립적인 원본을 만든다. 이 원본은 사람이 읽을 수도 있고, Claude Code 구조로도, CrewAI 구조로도 변환할 수 있어야 한다.

## 공통 필드

모든 하네스는 아래 항목을 공통으로 가진다.

| 필드 | 설명 |
| --- | --- |
| Goal | 이 하네스가 돕는 일 |
| Final Output | 마지막에 어떤 결과물이 나와야 하는가 |
| Audience | 누가 이 결과를 사용하는가 |
| Human Workflow | 사람이 직접 한다면 어떤 절차로 일하는가 |
| Team Pattern | Pipeline, Fan-out/Fan-in 같은 협업 패턴 |
| Agents | 어떤 역할이 필요한가 |
| Skills | 각 역할이 따르는 작업 매뉴얼 |
| Orchestrator | 순서, 전달물, 실패 처리 |
| Test Prompts | 정상, 애매함, 실패 위험 사례 |
| Evolution Log | 실제 실행 후 고칠 규칙 |

## 최소 원본 템플릿

```md
## Harness Core

### Goal

- 

### Final Output

- 

### Audience

- 

### Human Workflow

1.
2.
3.

### Team Pattern

- Pattern:
- Why:

### Agents

| Agent | Responsibility | Input | Output | Must Avoid |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

### Skills

| Skill | Used By | Procedure Summary | Quality Bar |
| --- | --- | --- | --- |
|  |  |  |  |

### Orchestrator

1.
2.
3.

### Test Prompts

| Type | Prompt | Expected Result |
| --- | --- | --- |
| Normal |  |  |
| Ambiguous |  |  |
| Risky |  |  |

### Evolution Log

- What worked:
- What failed:
- What to change next:
```

## export 원칙

- 문서형 export는 사람이 빨리 이해할 수 있어야 한다.
- Claude Code export는 `.claude` 구조와 역할 파일로 이어질 수 있어야 한다.
- CrewAI export는 Python 실행 구조로 이어질 수 있어야 한다.
- export가 달라져도 Agent 책임과 테스트 기준은 크게 흔들리지 않아야 한다.
