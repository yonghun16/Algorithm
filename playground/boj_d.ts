/* ------------------------------------------------------------
 * Sub    : [BOJ] 문제 제목
 * Date   : 2026-12-15
 * Link   : https://www.acmicpc.net/problem/
 * Level  :
 * Tag    : TS,
 * ------------------------------------------------------------
 * Approach
 * 풀이 접근 방법
 * ------------------------------------------------------------
 */

import * as fs from "fs";

/* 📥 Input */
const path: string | number = fs.existsSync("./input1.txt")
  ? "./input1.txt"
  : 0;
const input: string = fs.readFileSync(path, "utf-8");

type InputData = {};

const getInputData = (input: string): InputData => {
  const lines: string[] = input.trim().split(/\r?\n+/);
  return {};
};

/* ⚙️ Logic */
const solution = (data: InputData): string => {
  return "";
};

/* 📤 Output */
const printResult = (result: unknown): void => {
  console.log(result);
};

/* 🚀 Run Program */
(() => {
  const data = getInputData(input);
  printResult(solution(data));
})();
