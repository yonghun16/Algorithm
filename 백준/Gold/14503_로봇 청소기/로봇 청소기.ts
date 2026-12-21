/* ------------------------------------------------------------
 * Sub    : [BOJ] 14503 로봇 청소기
 * Date   : 2026-12-11
 * Link   : https://www.acmicpc.net/problem/14503
 * Level  : Gold 5
 * Tag    : TS, 구현, 시뮬레이션
 * ------------------------------------------------------------
 * Approach
 * 로봇의 상태(위치, 방향)를 그대로 시뮬레이션한다.
 * - 방향 direction: 0 북, 1 동, 2 남, 3 서 → 행/열 변화량 배열 DELTA_ROW, DELTA_COL로 표현한다.
 * - 반시계 90도 회전은 direction → (direction + 3) % 4 로 표현한다.
 * - 현재 칸이 빈 칸이면 청소 표시(2)를 하고 카운트를 올린다.
 * - 왼쪽으로 돌면서 최대 4번 확인하여 청소되지 않은 빈 칸으로 전진한다.
 *   네 방향 모두 전진할 수 없으면 방향을 유지한 채 후진하고,
 *   뒤가 벽이면 작동을 멈춘다.
 * 각 칸은 한 번만 청소 표시되므로 상태 변화는 최대 N*M번이고 종료가 보장된다.
 * ------------------------------------------------------------
 */

import * as fs from "fs";

// 방향: 0 북, 1 동, 2 남, 3 서
const DELTA_ROW: readonly number[] = [-1, 0, 1, 0];
const DELTA_COL: readonly number[] = [0, 1, 0, -1];

const EMPTY = 0;
const WALL = 1;
const CLEANED = 2;

/* 📥 Input */
const filePath: string = "./input1.txt";
const inputPath: string | number = fs.existsSync(filePath) ? filePath : 0;
const rawInput: string = fs.readFileSync(inputPath, "utf-8");

type InputData = {
  n: number;
  m: number;
  row: number;
  col: number;
  direction: number;
  room: number[][];
};

const getInputData = (input: string): InputData => {
  const lines: string[] = input
    .split(/\r?\n/)
    .map((line) => line.trim())
    .filter((line) => line !== "");

  const [n, m] = lines[0].split(/\s+/).map(Number);
  const [row, col, direction] = lines[1].split(/\s+/).map(Number);
  const room = lines
    .slice(2, 2 + n)
    .map((line) => line.split(/\s+/).map(Number));

  return { n, m, row, col, direction, room };
};

/* ⚙️ Logic */
const cleanRoom = (data: InputData): string => {
  const room: number[][] = data.room.map((roomRow) => [...roomRow]);
  let row = data.row;
  let col = data.col;
  let direction = data.direction;
  let cleanedCount = 0;

  while (true) {
    if (room[row][col] === EMPTY) {
      room[row][col] = CLEANED;
      cleanedCount++;
    }

    let hasMoved = false;
    for (let i = 0; i < 4; i++) {
      direction = (direction + 3) % 4; // 반시계 90도 회전
      const nextRow = row + DELTA_ROW[direction];
      const nextCol = col + DELTA_COL[direction];
      if (room[nextRow][nextCol] === EMPTY) {
        row = nextRow;
        col = nextCol;
        hasMoved = true;
        break;
      }
    }

    if (!hasMoved) {
      // 네 방향 모두 청소된 칸 또는 벽: 방향 유지한 채 후진
      const backRow = row - DELTA_ROW[direction];
      const backCol = col - DELTA_COL[direction];
      if (room[backRow][backCol] === WALL) {
        return String(cleanedCount);
      }
      row = backRow;
      col = backCol;
    }
  }
};

/* 📤 Output */
const printResult = (result: unknown): void => {
  console.log(result);
};

/* 🚀 Run Program */
(() => {
  const data = getInputData(rawInput);
  printResult(cleanRoom(data));
})();
