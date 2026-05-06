# Blog Writing Claude Code Export

이 폴더는 같은 블로그 하네스를 Claude Code 구조로 내보낼 때 어떤 형태가 되는지 보여주는 예시다.

## 예시 구조

```text
.claude/
  agents/
    researcher.md
    structurer.md
    writer.md
    reviewer.md
  skills/
    blog-orchestrator/
      SKILL.md
    research-guide/
      SKILL.md
    outline-guide/
      SKILL.md
    draft-guide/
      SKILL.md
    review-guide/
      SKILL.md
```

## 특징

- 역할 파일 중심으로 팀 구성을 만든다.
- Orchestrator Skill이 전체 흐름의 입구가 된다.
- 문서형 청사진보다 실행 지향성이 높다.

## 호출 예시

```text
/blog-orchestrator Git 브랜치 개념을 입문자에게 설명하는 글을 만들어줘.
```
