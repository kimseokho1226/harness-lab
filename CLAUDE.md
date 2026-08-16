# Universal Harness Lab

하네스 엔지니어링 실습 프로젝트. 일상 업무를 Agent/Skill/Orchestrator/Test/Evolution 구조로 바꾸는 감각을 익히는 교육용 스킬 랩.

## 아키텍처

```
universal-harness-lab/
  claude/           # Claude Code 배포본 (skills/harness-lab/SKILL.md)
  codex/            # Codex CLI 배포본
  gemini/           # Gemini 배포본 (GEMINI.md)
  docs/             # 플랫폼 중립 문서 (설계 원칙·템플릿·사례)
  README.md         # 전체 안내
```

## 핵심 파일

- `claude/skills/harness-lab/SKILL.md` — Claude Code용 harness-lab 스킬 본체
- `docs/core-model.md` — 플랫폼 중립 하네스 설계 원본 구조
- `docs/export-targets.md` — Claude Code·Codex·CrewAI 등 export 대상 목록
- `docs/project-standard.md` — 프로젝트 표준 규약

## 명령어

| 명령어 | 설명 |
|--------|------|
| `cp -R claude/skills/harness-lab ~/.claude/skills/` | 개인용 스킬 설치 (전체 프로젝트에서 사용) |
| `cp -R claude/skills/harness-lab .claude/skills/` | 프로젝트 한정 스킬 설치 |
| `/harness-lab <요청>` | Claude Code에서 스킬 직접 호출 |

## 주의 사항

- 새 스킬·Agent 추가 후 Claude Code 세션을 새로 열어야 반영됨
- Subagent는 메인 세션의 스킬을 자동 상속하지 않음 — Agent 파일 frontmatter에 `skills:` 명시 필요
- `docs/`는 플랫폼 중립 원본, `claude/`·`codex/`·`gemini/`는 플랫폼별 export — 원본 수정 후 각 export 동기화 필요

## 워크플로우

1. 청사진 제안 단계: `/harness-lab <요청>` → 역할·흐름 확인
2. 실행 하네스 생성: 승인 후 `.claude/agents/`, `.claude/skills/`, `CLAUDE.md` 자동 생성
3. 실행 후 Evolution Log(`docs/` 또는 생성된 하네스 내)에 개선 기록
