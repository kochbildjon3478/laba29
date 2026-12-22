import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

# Лабораторная работа 29. Проверка локального HTTP-сервиса.

BASE_URL = "http://127.0.0.1:8765"


def request(path):
    try:
        with urlopen(BASE_URL + path, timeout=3) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        return error.code, json.loads(error.read().decode("utf-8"))
    except URLError as error:
        print("Не удалось подключиться к серверу:", error)
        raise


def main():
    tests = [
        ("/health", 200),
        ("/predict?" + urlencode({"text": "ошибка в игре"}), 200),
        ("/predict", 400),
        ("/unknown", 404)
    ]

    for path, expected_status in tests:
        status, result = request(path)
        print(f"HTTP {status}: {result}")
        assert status == expected_status, (
            f"Ожидался статус {expected_status}, получен {status}"
        )


if __name__ == "__main__":
    main()
