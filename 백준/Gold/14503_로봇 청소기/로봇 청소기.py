# ------------------------------------------------------------
# Sub    : [BOJ] 14503 로봇 청소기
# Date   : 2026-12-11
# Link   : https://www.acmicpc.net/problem/14503
# Level  : Gold 5
# Tag    : Python, 구현, 시뮬레이션
# ------------------------------------------------------------
# Approach
# 로봇의 상태(위치, 방향)를 그대로 시뮬레이션한다.
# - 방향 direction: 0 북, 1 동, 2 남, 3 서 → 행/열 변화량을 튜플로 미리 정의한다.
# - 반시계 90도 회전은 direction → (direction + 3) % 4 로 표현한다.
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
DELTA_ROW = (-1, 0, 1, 0)
DELTA_COL = (0, 1, 0, -1)

EMPTY = 0
WALL = 1
CLEANED = 2


# 📥 Input
def read_raw_input() -> str:
    file_path = "./input2.txt"
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


class InputData(NamedTuple):
    n: int
    m: int
    row: int
    col: int
    direction: int
    room: tuple[tuple[int, ...], ...]


def get_input_data() -> InputData:
    lines = [line for line in read_raw_input().splitlines() if line.strip()]
    n, m = map(int, lines[0].split())
    row, col, direction = map(int, lines[1].split())
    room = tuple(tuple(map(int, line.split())) for line in lines[2 : 2 + n])
    return InputData(n, m, row, col, direction, room)


# ⚙️ Logic
def clean_room(data: InputData) -> int:
    room = [list(room_row) for room_row in data.room]
    row, col, direction = data.row, data.col, data.direction
    cleaned_count = 0

    while True:
        if room[row][col] == EMPTY:
            room[row][col] = CLEANED
            cleaned_count += 1

        for _ in range(4):
            direction = (direction + 3) % 4  # 반시계 90도 회전
            next_row = row + DELTA_ROW[direction]
            next_col = col + DELTA_COL[direction]
            if room[next_row][next_col] == EMPTY:
                row, col = next_row, next_col
                break
        else:
            # 네 방향 모두 청소된 칸 또는 벽: 방향 유지한 채 후진
            back_row = row - DELTA_ROW[direction]
            back_col = col - DELTA_COL[direction]
            if room[back_row][back_col] == WALL:
                return cleaned_count
            row, col = back_row, back_col


# 📤 Output
def print_result(result: int) -> None:
    print(result)


# 🚀 Run Program
if __name__ == "__main__":
    data = get_input_data()
    print_result(clean_room(data))
