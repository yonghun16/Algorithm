import os
import sys
from typing import NamedTuple

DELTA_ROW = (-1, 0, 1, 0)
DELTA_COL = (0, 1, 0, -1)

EMPTY = 0
WALL = 1
CLEANED = 2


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


def solution(data: InputData) -> int:
    row, col, direction = data.row, data.col, data.direction
    room = [list(room_row) for room_row in data.room]
    cleaned_count = 0

    while True:
        if room[row][col] == EMPTY:
            room[row][col] = CLEANED
            cleaned_count += 1

        for _ in range(4):
            direction = (direction + 3) % 4
            next_row = row + DELTA_ROW[direction]
            next_col = col + DELTA_COL[direction]
            if room[next_row][next_col] == EMPTY:
                row, col = next_row, next_col
                break
        else:
            back_row = row - DELTA_ROW[direction]
            back_col = col - DELTA_COL[direction]
            if room[back_row][back_col] == WALL:
                return cleaned_count
            row, col = back_row, back_col


def print_result(result: int) -> None:
    print(result)


if __name__ == "__main__":
    data = get_input_data()
    print_result(solution(data))
