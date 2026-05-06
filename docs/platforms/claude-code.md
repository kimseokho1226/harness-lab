# Claude Code 설치와 사용

## 전역 설치

```bash
mkdir -p ~/.claude/skills
cp -R skills/harness-lab ~/.claude/skills/
```

특정 프로젝트에서만 쓰고 싶다면 프로젝트 루트에서 아래처럼 복사합니다.

```bash
mkdir -p .claude/skills
cp -R /path/to/harness-engineering-lab/skills/harness-lab .claude/skills/
```

설치 후에는 새 Claude Code 세션을 여는 편이 가장 안전합니다.

## 호출 예시

Claude Code에서는 슬래시 명령 또는 자연어 요청 모두 가능합니다.

```text
/harness-lab 여행 계획 하네스를 만들어줘.
```

또는:

```text
내 블로그 글쓰기 업무를 작은 에이전트 팀 하네스로 바꿔줘.
처음 보는 사람도 이해할 수 있게 역할과 작업 순서를 설명해줘.
```

## 실행 하네스 예시 구조

Claude Code에서는 보통 아래와 같은 구조를 사용합니다.

```text
.claude/
  agents/
    trip-researcher.md
    trip-planner.md
    budget-reviewer.md
  skills/
    trip-planning-orchestrator/
      SKILL.md
    trip-research-guide/
      SKILL.md
```
