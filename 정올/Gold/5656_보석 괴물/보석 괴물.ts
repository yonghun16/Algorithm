/* ------------------------------------------------------------
 * Sub    : [JOL] 보석 괴물
 * Date   : 2026-12-17
 * Link   : https://jungol.co.kr/problem/5656
 * Level  : Gold V
 * Tag    : TS, 누적합, 해시
 * ------------------------------------------------------------
 * Approach
 * 각 자리 숫자 d에서 1을 뺀 값(d-1)의 접두합 P를 구한다.
 * 구간 합 = 구간 길이 <=> Σ(d-1) = 0 <=> P_r = P_{l-1}
 * 따라서 같은 접두합 값을 가진 두 위치를 고르는 경우의 수를 센다.
 * 접두합 값의 등장 횟수를 해시 맵에 기록하며 한 번 순회 -> O(n)
 * ------------------------------------------------------------
 */

declare const require: (name: string) => any;
const fs: any = require("fs");

/* 📥 Input */
const filePath: string = "./input1.txt";
const path: string | number = fs.existsSync(filePath) ? filePath : 0;
const input: string = fs.readFileSync(path, "utf-8");

type InputData = {
  n: number;
  s: string;
};

const getInputData = (input: string): InputData => {
  const tokens: string[] = input.split(/\s+/).filter((t) => t.length > 0);
  const n: number = Number(tokens[0]);
  const s: string = tokens[1].slice(0, n);
  return { n, s };
};

/* ⚙️ Logic */
const solution = (data: InputData): number => {
  const { s } = data;

  const cnt = new Map<number, number>();
  cnt.set(0, 1); // 빈 접두합(P_0 = 0)
  let prefix = 0;
  let ans = 0;

  for (const ch of s) {
    prefix += (ch.charCodeAt(0) - "0".charCodeAt(0)) - 1; // 자리 숫자 - 1
    const seen = cnt.get(prefix) ?? 0;
    ans += seen; // 같은 접두합이었던 위치와 짝을 이룸
    cnt.set(prefix, seen + 1);
  }

  return ans;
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
