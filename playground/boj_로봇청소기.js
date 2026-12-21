const fs = require("fs");

/* 📥 Input */
const filePath = "./input1.txt";
const path = fs.existsSync(filePath) ? filePath : 0;
const rawInput = fs.readFileSync(path, "utf-8");

const getInputData = (input) => {
  let lines = input.trim().split(/\r?\n+/);
};

/* ⚙️ Logic */
const solution = () => {};

/* 📤 Output */
const printResult = (result) => {
  console.log(result);
};

/* 🚀 Run Program */
(() => {
  const data = getInputData(rawInput);
  printResult(solution(data));
})();

(() => {
  const data = getInputData(rawInput);
  printResult(solution(data));
})();
