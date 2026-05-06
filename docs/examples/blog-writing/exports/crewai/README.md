# Blog Writing CrewAI Export

이 폴더는 같은 블로그 하네스를 CrewAI 프로젝트로 내보낼 때 어떤 형태가 되는지 보여주는 예시다.

## 예시 구조

```text
blog-writing-crew/
  agents.yaml
  tasks.yaml
  crew.py
  main.py
```

## 특징

- Python 런타임에서 실제로 실행 가능한 구조를 목표로 한다.
- Agent, Task, Crew 조립 코드가 필요하다.
- 문서형이나 Claude형보다 자동 실행에 가깝다.

## 실행 이미지

1. `Researcher`가 조사 결과를 만든다.
2. `Structurer`가 구조안을 만든다.
3. `Writer`가 초안을 만든다.
4. `Reviewer`가 품질 점검을 한다.
