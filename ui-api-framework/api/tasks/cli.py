import json
import sys

from api.services import OrderService


def main() -> None:
    payload = json.loads(sys.stdin.read() or "{}")
    result = OrderService().create_order(payload)
    output = {"status": result.status_code, "body": result.json()}
    print(json.dumps(output))


if __name__ == "__main__":
    main()
