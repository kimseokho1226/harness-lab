# GEMINI.md — Universal Harness Bootstrap (Gemini CLI 진입점)

이 파일은 Gemini CLI가 작업을 시작할 때 자동으로 읽는 컨텍스트 파일이다. universal-harness-lab의 공통 규약을 Gemini 환경에서도 동일하게 적용하기 위한 부트스트랩이다.

## 공통 원본

- 마스터: `C:\Users\kimseokho\universal-harness-lab\` (Windows)
- 미러: `~/universal-harness-lab/` (NAS)
- harness-lab 스킬 본체: `claude/skills/harness-lab/SKILL.md`
- 메타 문서: `docs/{core-model.md, project-standard.md, export-targets.md, platforms/}`

Gemini CLI는 표준상 `.gemini/skills/` 디렉터리를 인식하지 않으므로, 본격 하네스 작업이 필요하면 universal-harness-lab의 `claude/skills/harness-lab/SKILL.md`와 `docs/`를 직접 읽고 그 규약을 따른다.

## 프로젝트 진입 시 읽기 순서

1. `C:\Users\kimseokho\universal-harness-lab\docs\project-standard.md` (있으면)
2. 프로젝트 `README.md`
3. 프로젝트 `docs/harness/README.md` (있으면)
4. 프로젝트 `docs/harness/current-work.md` (있으면)
5. 프로젝트 `docs/harness/handoff.md` (있으면)

## 작업 규칙

- 큰 작업이면 먼저 work brief를 만든다.
- 끝나면 current-work.md와 handoff.md를 갱신한다.
- 실패 사례는 태그로 남긴다.
- 공통 템플릿은 `universal-harness-lab/docs/templates/` 참조.

## 동작 원칙

- 에이전트의 기본 대화 및 답변 언어는 **한국어**로 하며, 모든 설명과 피드백은 한국어를 기본으로 제공한다.
- `docs/harness` 구조가 있으면 먼저 읽고 그 흐름을 따른다.
- 없으면 복잡한 작업에서 최소 하네스 구조 도입을 먼저 제안한다.
- 질문에 먼저 답하고, 근거와 다음 작업자를 위한 기록을 남긴다.

## Karpathy 4원칙 (하네스 설계 전 점검)

1. **Think Before Coding** — 청사진 먼저, 파일은 나중에
2. **Simplicity First** — 더 단순한 방법이 있는가
3. **Surgical Changes** — 꼭 필요한 것만 바꾼다
4. **Goal-Driven Execution** — 구조 만들기 자체가 목표가 되지 않게

## Gemini CLI 환경 메모

- Gemini는 GEMINI.md 한 파일만 자동 컨텍스트로 사용한다 (Claude Code의 CLAUDE.md, Codex의 AGENTS.md와 같은 역할).
- 별도 skills/agents 디렉터리 발견 메커니즘이 표준에 없으므로, 작업이 깊어지면 universal-harness-lab의 공통 원본을 명시적으로 읽도록 요청한다.
- 본인 사용처: Windows `C:\Users\kimseokho\.gemini\GEMINI.md`, NAS `~/.gemini/GEMINI.md` 두 위치에 부트스트랩으로 미러된다.
