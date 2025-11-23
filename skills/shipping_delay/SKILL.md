---
name: handling-shipping-delays
description: 배송 지연 상황을 확인하고 보상을 안내합니다. 배송이 늦어질 때 사용하세요.
---

# Handling Shipping Delays

## Quick Reference

| 지연 기간    | 대응 방법         | 보상             |
| :----------- | :---------------- | :--------------- |
| **1~2일**    | 사과 및 사유 설명 | 없음             |
| **3일 이상** | 사과 및 쿠폰 제안 | **2,000원 쿠폰** |
| **7일 이상** | 분실 의심 처리    | 전액 환불/재발송 |

## Knowledge Base

- [SCRIPTS.md](knowledge/SCRIPTS.md): 상황별 고객 응대 스크립트 (사과문, 쿠폰 제안 등)
- [LOGISTICS_FAQ.md](knowledge/LOGISTICS_FAQ.md): 택배사별 지연 이슈 및 배송 조회 방법

## Workflow

1.  지연 일수 확인 (`scripts/calculate_delay.py` 사용 가능)
2.  **Knowledge Base**의 스크립트를 참고하여 응대
3.  3일 이상 지연 시 `issuing-coupons` 스킬 사용 유도

## Scripts

`python scripts/calculate_delay.py <ORDER_DATE>`
