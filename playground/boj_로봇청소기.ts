declare const require: (name: string) => any;
const fs: any = require("fs");

const filePath: string = "./input1.txt";
const path: string | number = fs.existsSync(filePath) ? filePath : 0;
const rawInput: string = fs.readFileSync(path, "utf-8");

type InputData = {};

const getInputData = (input: string): InputData => {
  const lines: string[] = input;
  return {};
};

const solution = (data: InputData): unknown => {
  return;
};

const printResult = (result: unknown): void => {
  console.log(result);
};

(() => {
  const data = getInputData(rawInput);
  printResult(solution(data));
})();
