---
name: troubleshooting-technical-issues
description: 제품의 기술적인 문제를 진단하고 해결합니다. 복잡한 문제 해결, 증상 진단, AS 접수 필요 여부 판단 시 사용하세요.
---

# Troubleshooting Technical Issues

## Overview

이 스킬은 복잡한 기술적 문제를 단계별로 진단하고 해결책을 제시합니다. 단순 검색으로 해결되지 않는 문제에 사용합니다.

## Diagnostic Workflow

1.  **Symptom Analysis**: 사용자의 증상을 명확히 파악합니다.
2.  **Initial Check**: 기본 점검 사항을 확인합니다 (전원, 연결 등).
3.  **Diagnostic Tool**: 진단 스크립트를 실행하여 문제의 원인을 분석합니다.
    ```bash
    python skills/troubleshooting-technical-issues/scripts/diagnose.py --model <MODEL_NAME> --symptom <SYMPTOM_KEYWORD>
    ```
4.  **Solution Proposal**: 스크립트 결과를 바탕으로 해결책을 제시합니다.
5.  **Escalation**: 해결되지 않으면 AS 접수를 안내합니다.

## Common Issues

- **Power Issue**: 전원 안 켜짐, 중간에 꺼짐
- **Connectivity**: Wi-Fi 연결 실패, 앱 연동 불가
- **Performance**: 소음 발생, 흡입력 저하, 공기 청정 안됨

## Tools

- `diagnose.py`: 증상별 원인 및 해결책 데이터베이스 조회 시뮬레이션
