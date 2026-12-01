def min_presses(t: int):
    """T초를 맞추는 최소 버튼 횟수 (a, b, c)를 반환한다. 불가능하면 None."""
    if t % 10 != 0:
        return None

    units = t // 10          # 10초 단위: A=30, B=6, C=1
    best = None

    for a in range(units // 30 + 1):
        remain_a = units - 30 * a
        for b in range(remain_a // 6 + 1):
            c = remain_a - 6 * b
            total = a + b + c
            if best is None or total < best[0]:
                best = (total, a, b, c)

    return best


def main():
    t = int(input())
    result = min_presses(t)
    if result is None:
        print(-1)
    else:
        _, a, b, c = result
        print(a, b, c)


if __name__ == "__main__":
    main()