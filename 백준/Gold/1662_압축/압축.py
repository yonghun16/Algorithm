# ------------------------------------------------------------
# Sub    : [BOJ] 압축
# Date   : 2026-12-02
# Link   : https://www.acmicpc.net/problem/1662
# Level  : Gold 4
# Tag    : Python, Stack, String
# ------------------------------------------------------------
# Approach
# 스택으로 괄호 그룹마다 (괄호 이전까지의 길이, 반복 횟수 K)를 저장한다.
# 숫자 뒤가 '('이면 그룹 시작, ')'이면 그룹을 닫아 길이 = 이전 길이 + K * 그룹 길이로 갱신한다.
# 숫자 중 '('가 뒤따르지 않는 것은 길이 1짜리 일반 문자이다.
# ------------------------------------------------------------

import os
import sys

if os.path.exists("./input_test.txt"):
    sys.stdin = open("./input_test.txt", "r", encoding="utf-8")  # noqa: SIM115

input = sys.stdin.readline
sys.setrecursionlimit(10**6)


# 📥 Input
def get_input_data() -> str:
    return input().strip()


# ⚙️ Logic
def solution(s: str) -> int:
    stack: list[tuple[int, int]] = []  # (그룹 시작 전까지의 길이, 반복 횟수 K)
    length = 0

    # 각 문자와 그 다음 문자를 짝지어 순회 (마지막 문자의 다음은 공백으로 대체)
    for c, nxt in zip(s, s[1:] + " "):
        if c == "(":
            continue  # 숫자 뒤에서 이미 그룹을 열었으므로 무시
        if c == ")":
            prev_length, k = stack.pop()
            length = prev_length + k * length
        elif nxt == "(":
            stack.append((length, int(c)))
            length = 0
        else:
            length += 1

    return length


# 📤 Output
def print_result(result: int) -> None:
    print(result)


# 🚀 Run Program
if __name__ == "__main__":
    data = get_input_data()
    result = solution(data)
    print_result(result)
