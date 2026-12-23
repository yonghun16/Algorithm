const fs = require("fs");

const filePath = "./input1.txt";
const inputPath = fs.existsSync(filePath) ? filePath : 0;
const rawInput = fs.readFileSync(inputPath, "utf-8");

const getInputData = (input) => {
  const lines = input
    .split("\n")
    .map((line) => line.trim())
    .filter((line) => line !== "");

  const [n, m] = lines[0].split(" ").map(Number);
  const [row, col, direction] = lines[1].split(" ").map(Number);
  const room = lines.slice(2, 2 + n).map((line) => line.split(" ").map(Number));

  return { n, m, row, col, direction, room };
};

const cleanRoom = (data) => {
  const room = data.room.map((roomRow) => [...roomRow]);
};

const printResult = (result) => {};

(() => {
  const data = getInputData(rawInput);
  printResult(cleanRoom(data));
})();
