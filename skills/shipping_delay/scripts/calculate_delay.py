import sys
from datetime import datetime, timedelta


def calculate_delay(order_date_str):
    try:
        order_date = datetime.strptime(order_date_str, "%Y-%m-%d")
        today = datetime.now()
        # 가상의 배송 예정일은 주문 + 2일
        expected_date = order_date + timedelta(days=2)

        if today <= expected_date:
            return 0

        delay = (today - expected_date).days
        return delay
    except ValueError:
        return -1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python calculate_delay.py YYYY-MM-DD")
        sys.exit(1)

    delay = calculate_delay(sys.argv[1])
    if delay == -1:
        print("Invalid date format.")
    else:
        print(f"{delay}")
