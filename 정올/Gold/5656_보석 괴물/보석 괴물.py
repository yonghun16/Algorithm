# ------------------------------------------------------------
# Sub    : [JOL] 보석 괴물
# Date   : 2026-12-15
# Link   : https://jungol.co.kr/problem/5656
# Level  : Gold V
# Tag    : Python, 누적합, 해시
# ------------------------------------------------------------
# Approach
# 각 자리 숫자 d에서 1을 뺀 값(d-1)의 접두합 P를 구한다.
# 구간 합 = 구간 길이 <=> Σ(d-1) = 0 <=> P_r = P_{l-1}
# 따라서 같은 접두합 값을 가진 두 위치를 고르는 경우의 수를 센다.
# 접두합 값의 등장 횟수를 해시 맵에 기록하며 한 번 순회 -> O(n)
# ------------------------------------------------------------

import os
import sys
from collections import defaultdict


# 📥 Input
def read_lines() -> list[str]:
    path = "./input1.txt"
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read().splitlines()
    return sys.stdin.read().splitlines()


def get_input_data() -> tuple:
    tokens = "\n".join(read_lines()).split()
    n = int(tokens[0])
    s = tokens[1][:n]
    return (n, s)


# ⚙️ Logic
def solution(data: tuple) -> int:
    _, s = data

    cnt = defaultdict(int)
    cnt[0] = 1  # 빈 접두합(P_0 = 0)
    prefix = 0
    ans = 0

    for ch in s:
        prefix += (ord(ch) - ord("0")) - 1  # 자리 숫자 - 1
        ans += cnt[prefix]  # 같은 접두합이었던 위치와 짝을 이룸
        cnt[prefix] += 1

    return ans


# 📤 Output
def print_result(result) -> None:
    print(result)


# 🚀 Run Program
if __name__ == "__main__":
    data = get_input_data()
    print_result(solution(data))
