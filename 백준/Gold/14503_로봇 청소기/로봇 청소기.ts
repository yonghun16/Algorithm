/* ------------------------------------------------------------
 * Sub    : [BOJ] 14503 로봇 청소기
 * Date   : 2026-12-11
 * Link   : https://www.acmicpc.net/problem/14503
 * Level  : Gold 5
 * Tag    : TS, 구현, 시뮬레이션
 * ------------------------------------------------------------
 * Approach
 * 로봇의 상태(위치, 방향)를 그대로 시뮬레이션한다.
 * - 방향 d: 0 북, 1 동, 2 남, 3 서 → 행/열 변화량 배열 DR, DC로 표현한다.
 * - 반시계 90도 회전은 d → (d + 3) % 4 로 표현한다.
 * - 현재 칸이 빈 칸이면 청소 표시(2)를 하고 카운트를 올린다.
 * - 왼쪽으로 돌면서 최대 4번 확인하여 청소되지 않은 빈 칸으로 전진한다.
 *   네 방향 모두 전진할 수 없으면 방향을 유지한 채 후진하고,
 *   뒤가 벽이면 작동을 멈춘다.
 * 각 칸은 한 번만 청소 표시되므로 상태 변화는 최대 N*M번이고 종료가 보장된다.
 * ------------------------------------------------------------
 */

import * as fs from "fs";

// 방향: 0 북, 1 동, 2 남, 3 서
const DR: readonly number[] = [-1, 0, 1, 0];
const DC: readonly number[] = [0, 1, 0, -1];

const CLEAN_EMPTY = 0;
const WALL = 1;
const CLEANED = 2;

/* 📥 Input */
const filePath: string = "./input1.txt";
const path: string | number = fs.existsSync(filePath) ? filePath : 0;
const inputLines: string = fs.readFileSync(path, "utf-8");

type InputData = {
  n: number;
  m: number;
  r: number;
  c: number;
  d: number;
  grid: number[][];
};

const getInputData = (inputLines: string): InputData => {
  const lines: string[] = inputLines.trim().split(/\r?\n/);
  const [n, m] = lines[0].trim().split(/\s+/).map(Number);
  const [r, c, d] = lines[1].trim().split(/\s+/).map(Number);
  const grid = lines
    .slice(2, 2 + n)
    .map((line) => line.trim().split(/\s+/).map(Number));

  return { n, m, r, c, d, grid };
};

/* ⚙️ Logic */
const solution = (data: InputData): string => {
  const room: number[][] = data.grid.map((row) => [...row]);
  let r = data.r;
  let c = data.c;
  let d = data.d;
  let cleaned = 0;

  while (true) {
    if (room[r][c] === CLEAN_EMPTY) {
      room[r][c] = CLEANED;
      cleaned++;
    }

    let moved = false;
    for (let i = 0; i < 4; i++) {
      d = (d + 3) % 4; // 반시계 90도 회전
      const nr = r + DR[d];
      const nc = c + DC[d];
      if (room[nr][nc] === CLEAN_EMPTY) {
        r = nr;
        c = nc;
        moved = true;
        break;
      }
    }

    if (!moved) {
      // 네 방향 모두 청소된 칸 또는 벽: 방향 유지한 채 후진
      const br = r - DR[d];
      const bc = c - DC[d];
      if (room[br][bc] === WALL) {
        return String(cleaned);
      }
      r = br;
      c = bc;
    }
  }
};

/* 📤 Output */
const printResult = (result: unknown): void => {
  console.log(result);
};

/* 🚀 Run Program */
(() => {
  const data = getInputData(inputLines);
  printResult(solution(data));
})();
