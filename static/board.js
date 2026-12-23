const form = document.querySelector("form");
const cells = Array.from(form.querySelectorAll("input"));
const message = document.querySelector('[role="status"]');

function resetFeedback() {
  message.textContent = "";
  for (const cell of cells) {
    cell.removeAttribute("aria-invalid");
    if (cell.classList.contains("filled")) {
      cell.value = "";
      cell.classList.remove("filled");
    }
  }
}

function loadPuzzle(grid) {
  resetFeedback();
  cells.forEach((cell, i) => {
    cell.value = cell.dataset.clue = grid[i] === "." ? "" : grid[i];
  });
  (cells.find(cell => !cell.value) || cells[0]).focus();
}

document.querySelector("#example").onclick = () => loadPuzzle(form.dataset.example);
document.querySelector("#clear").onclick = () => loadPuzzle(".".repeat(81));

cells.forEach((cell, i) => {
  cell.onfocus = () => cell.select();
  cell.onclick = () => cell.select();
  cell.oninput = () => {
    if (cell.value && !/^[1-9]$/.test(cell.value)) {
      cell.value = cell.classList.contains("filled") ? cell.defaultValue : cell.dataset.clue;
      cell.select();
      return;
    }
    const digit = cell.value;
    resetFeedback();
    cell.value = cell.dataset.clue = digit;
  };
  cell.onkeydown = event => {
    const offsets = {ArrowUp: -9, ArrowDown: 9, ArrowLeft: -1, ArrowRight: 1};
    const step = offsets[event.key];
    if (!step) return;
    event.preventDefault();
    if ((step === -1 && i % 9 === 0) || (step === 1 && i % 9 === 8)) return;
    cells[i + step]?.focus();
  };
});

// Re-solving should always use the original clues.
form.addEventListener("formdata", event => {
  cells.forEach(cell => {
    if (cell.classList.contains("filled")) event.formData.set(cell.name, "");
  });
});
