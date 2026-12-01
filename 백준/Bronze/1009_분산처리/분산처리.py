def last_computer(a: int, b: int) -> int:
    """a^b번째 데이터를 처리하는 컴퓨터 번호(1~10)를 반환한다."""
    r = pow(a, b, 10)  # 큰 거듭제곱을 직접 계산하지 않고 나머지만 구함
    return r if r != 0 else 10


def main():
    t = int(input())
    for _ in range(t):
        a, b = map(int, input().split())
        print(last_computer(a, b))


if __name__ == "__main__":
    main()