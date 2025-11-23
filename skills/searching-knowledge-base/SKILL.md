---
name: searching-knowledge-base
description: 제품 매뉴얼, FAQ, 기술 문서를 검색하여 정보를 제공합니다. 일반적인 문의나 제품 사용법에 대해 질문할 때 사용하세요.
---

# Searching Knowledge Base

## Overview

이 스킬은 회사의 방대한 지식 베이스(Knowledge Base)를 검색하여 고객의 질문에 답변합니다.

## Resources

- **FAQ**: 자주 묻는 질문 모음 (배송, 결제, 계정 등) -> [data/faq.md](data/faq.md)
- **Product Manuals**: 제품별 상세 사용 설명서 -> [data/manuals.md](data/manuals.md)
- **Error Codes**: 에러 코드 의미 및 간단 조치 -> [data/error_codes.md](data/error_codes.md)

## Search Workflow

1.  **키워드 추출**: 사용자 질문에서 핵심 키워드(예: "전원 안 켜짐", "E01 에러")를 식별합니다.
2.  **검색 (Grep)**: `grep` 명령어를 사용하여 관련 문서를 검색합니다.
    ```bash
    grep -i "KEYWORD" skills/searching-knowledge-base/data/*.md
    ```
3.  **정보 통합**: 검색 결과를 바탕으로 답변을 구성합니다.
4.  **답변 불가 시**: "지식 베이스에서 관련 정보를 찾을 수 없습니다. 기술 지원팀 연결을 도와드릴까요?"라고 안내합니다.
