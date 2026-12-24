const fs = require("fs");

const DELTA_ROW = [-1, 0, 1, 0];
const DELTA_COL = [0, 1, 0, -1];

const EMPTY = 0;
const WALL = 1;
const CLEANED = 2;

const filePath = "./input2.txt";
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

const printResult = (result) => {
  console.log(result);
};

(() => {
  const data = getInputData(rawInput);
  printResult(cleanRoom(data));
})();
