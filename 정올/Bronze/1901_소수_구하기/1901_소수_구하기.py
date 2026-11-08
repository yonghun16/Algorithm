# ------------------------------------------------------------
# Sub    : [BOJ] 소수 구하기
# Date   : 2026-11-08
# Link   : https://www.acmicpc.net/problem/1901
# Level  : Bronze 1
# Tag    : Python, Math
# ------------------------------------------------------------

import bisect
import os
import sys
from math import isqrt

if os.path.exists("./input_test.txt"):
    sys.stdin = open("./input_test.txt", "r", encoding="utf-8")  # noqa: SIM115

input = sys.stdin.readline

LIMIT = (
    1_000_000  # 출력은 1 이상 1,000,000 이하의 소수여야 하므로 이 범위만 사용
)


# 📥 Input
def get_input_data() -> list[int]:
    n = int(input())
    return [int(input()) for _ in range(n)]


# ⚙️ Logic
def build_primes(limit: int) -> list[int]:
    """limit 이하의 소수를 오름차순 리스트로 만든다 (에라토스테네스의 체)."""
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[0] = is_prime[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(limit + 1) if is_prime[i]]


def nearest_primes(m: int, primes: list[int]) -> list[int]:
    """m에 가장 가까운 소수들을 작은 수부터 돌려준다. 거리가 같으면 여러 개가 나온다."""
    idx = bisect.bisect_left(primes, m)  # primes[idx] >= m 인 첫 위치
    candidates = []
    if idx < len(primes):
        candidates.append(primes[idx])  # m 이상인 가장 작은 소수
    if idx > 0:
        candidates.append(primes[idx - 1])  # m 미만인 가장 큰 소수
    best = min(abs(p - m) for p in candidates)
    return sorted(p for p in candidates if abs(p - m) == best)


def solution(data: list[int]) -> list[list[int]]:
    primes = build_primes(LIMIT)  # 소수 목록은 한 번만 만든다
    return [nearest_primes(m, primes) for m in data]


# 📤 Output
def print_result(result: list[list[int]]) -> None:
    for nearest in result:
        print(" ".join(map(str, nearest)))


# 🚀 Run Program
if __name__ == "__main__":
    data = get_input_data()
    result = solution(data)
    print_result(result)
