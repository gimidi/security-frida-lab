import os


def encrypt(message):
    print("[encrypt] 호출됨")
    return message[::-1]


def main():
    print(f"[PID] {os.getpid()}")

    while True:
        message = input("입력: ")
        result = encrypt(message)
        print(f"결과: {result}")


if __name__ == "__main__":
    main()