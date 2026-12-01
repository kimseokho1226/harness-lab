# Codex 설치와 사용

## 전역 설치

### Windows PowerShell

```powershell
Copy-Item -Recurse -Force `
  "C:\path\to\universal-harness-lab\skills\harness-lab" `
  "$HOME\.codex\skills\"
```

예를 들어 이 저장소를 `C:\Users\kimseokho\universal-harness-lab`에 클론했다면:

```powershell
Copy-Item -Recurse -Force `
  "C:\Users\kimseokho\universal-harness-lab\skills\harness-lab" `
  "$HOME\.codex\skills\"
```

### macOS/Linux

```bash
mkdir -p ~/.codex/skills
cp -R skills/harness-lab ~/.codex/skills/
```

설치 후에는 새 Codex 세션을 여는 편이 가장 안전합니다.

## 호출 예시

Codex에서는 보통 슬래시 명령보다 자연어 요청이 더 잘 맞습니다.

프로젝트 이름은 `Universal Harness Lab`이지만, 실제 호출은 `harness-lab` 스킬 이름으로 하는 편이 자연스럽습니다.

```text
harness-lab를 사용해서 블로그 글쓰기 하네스를 만들어줘.
```

또는:

```text
내 블로그 글쓰기 업무를 작은 에이전트 팀 하네스로 바꿔줘.
처음 보는 사람도 이해할 수 있게 역할과 작업 순서를 설명해줘.
```

## 실행 하네스 예시 구조

Codex에서는 보통 문서 중심 구조가 이해하기 쉽습니다.

```text
docs/
  harness/
    blueprint.md
    agents/
      researcher.md
      writer.md
      reviewer.md
    skills/
      blog-orchestrator.md
      research-guide.md
    tests/
      prompts.md
    evolution-log.md
```
