/* ------------------------------------------------------------
 * Sub    : [] 문제 제목
 * Date   : 2026-12-21
 * Link   :
 * Level  :
 * Tag    : TS,
 * ------------------------------------------------------------
 * Approach
 * 풀이 접근 방법
 * ------------------------------------------------------------
 */

declare const require: (name: string) => any;
const fs: any = require("fs");

/* 📥 Input */
const filePath: string = "./input1.txt";
const path: string | number = fs.existsSync(filePath) ? filePath : 0;
const rawInput: string = fs.readFileSync(path, "utf-8");

type InputData = {};

const getInputData = (input: string): InputData => {
  const lines: string[] = input.trim().split(/\r?\n+/);
  return {};
};

/* ⚙️ Logic */
const solution = (data: InputData): unknown => {
  return;
};

/* 📤 Output */
const printResult = (result: unknown): void => {
  console.log(result);
};

/* 🚀 Run Program */
(() => {
  const data = getInputData(rawInput);
  printResult(solution(data));
})();
