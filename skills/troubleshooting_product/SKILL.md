---
name: troubleshooting-product
description: 제품의 기술적인 문제를 진단하고 해결책을 제시합니다. 기기 고장, 오작동 문의 시 사용하세요.
---

# Troubleshooting Product Issues

## Overview

이 스킬은 제품별(공기청정기, 로봇청소기) 기술 문제 해결을 돕습니다.

## Knowledge Base

- [DIAGNOSTICS.md](knowledge/DIAGNOSTICS.md): 증상별 원인 및 해결 가이드
- [ERROR_CODES.md](knowledge/ERROR_CODES.md): 에러 코드 의미
- [MANUALS.md](knowledge/MANUALS.md): 제품 사용 설명서

## Workflow

1.  **증상 파악**: 모델명과 증상(에러코드 등) 확인
2.  **진단**: `ERROR_CODES.md` 또는 `DIAGNOSTICS.md` 검색
3.  **해결책 제시**: 자가 조치 방법 안내
4.  **AS 안내**: 해결 안 될 경우 AS 접수 안내

## Scripts

복잡한 문제 진단용:
`python scripts/diagnose.py --model <MODEL> --symptom <SYMPTOM>`
