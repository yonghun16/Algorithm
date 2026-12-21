# ------------------------------------------------------------
# Sub    : [BOJ] 14503 로봇 청소기
# Date   : 2026-12-11
# Link   : https://www.acmicpc.net/problem/14503
# Level  : Gold 5
# Tag    : Python, 구현, 시뮬레이션
# ------------------------------------------------------------
# Approach
# 로봇의 상태(위치, 방향)를 그대로 시뮬레이션한다.
# - 방향 d: 0 북, 1 동, 2 남, 3 서 → 행/열 변화량을 튜플로 미리 정의한다.
# - 반시계 90도 회전은 d → (d + 3) % 4 로 표현한다.
# - 현재 칸이 빈 칸이면 청소 표시(2)를 하고 카운트를 올린다.
# - 왼쪽으로 돌면서 최대 4번 확인하여 청소되지 않은 빈 칸으로 전진한다.
#   네 방향 모두 전진할 수 없으면(for-else) 방향을 유지한 채 후진하고,
#   뒤가 벽이면 작동을 멈춘다.
# 각 칸은 한 번만 청소 표시되므로 최대 N*M 번의 상태 변화만 일어나 종료가 보장된다.
# ------------------------------------------------------------

import os
import sys
from typing import NamedTuple

# 방향: 0 북, 1 동, 2 남, 3 서
DR = (-1, 0, 1, 0)
DC = (0, 1, 0, -1)

CLEAN_EMPTY = 0
WALL = 1
CLEANED = 2


# 📥 Input
def read_input_lines() -> list[str]:
    file_path = "./input2.txt"
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read().splitlines()
    return sys.stdin.read().splitlines()


class InputData(NamedTuple):
    n: int
    m: int
    r: int
    c: int
    d: int
    grid: tuple[tuple[int, ...], ...]


def get_input_data() -> InputData:
    lines = [line for line in read_input_lines() if line.strip()]
    n, m = map(int, lines[0].split())
    r, c, d = map(int, lines[1].split())
    grid = tuple(tuple(map(int, line.split())) for line in lines[2 : 2 + n])
    return InputData(n, m, r, c, d, grid)


# ⚙️ Logic
def solution(data: InputData) -> int:
    r, c, d = data.r, data.c, data.d
    room = [list(row) for row in data.grid]
    cleaned = 0
    cleaned = 0

    while True:
        if room[r][c] == CLEAN_EMPTY:
            room[r][c] = CLEANED
            cleaned += 1

        for _ in range(4):
            d = (d + 3) % 4  # 반시계 90도 회전
            nr, nc = r + DR[d], c + DC[d]
            if room[nr][nc] == CLEAN_EMPTY:
                r, c = nr, nc
                break
        else:
            # 네 방향 모두 청소된 칸 또는 벽: 방향 유지한 채 후진
            br, bc = r - DR[d], c - DC[d]
            if room[br][bc] == WALL:
                return cleaned
            r, c = br, bc


# 📤 Output
def print_result(result) -> None:
    print(result)


# 🚀 Run Program
if __name__ == "__main__":
    data = get_input_data()
    print_result(solution(data))
