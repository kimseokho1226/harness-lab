---
name: blog-orchestrator
description: 블로그 글쓰기 하네스의 전체 실행 흐름을 묶는 오케스트레이터
---

# Blog Orchestrator

## 실행 흐름

1. 요청에서 주제, 독자, 톤을 정리합니다.
2. `researcher`가 조사 노트를 만듭니다.
3. `writer`가 초안을 작성합니다.
4. 필요하면 `reviewer` 역할을 추가해 수정 의견을 받습니다.

## 기대 산출물

- 조사 노트
- 초안
- 수정 포인트
