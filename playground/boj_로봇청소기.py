import os
import sys
from typing import NamedTuple


def read_raw_input() -> str:
    file_path = "./input1.txt"
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


class InputData(NamedTuple):
    pass


def get_input_data() -> InputData:
    print(read_raw_input())
    # lines = read_raw_input().splitlines()
    return InputData()


def solution(data: InputData) -> None:
    pass


def print_result(result: str) -> None:
    pass


if __name__ == "__main__":
    data = get_input_data()
    print_result(solution(data))
