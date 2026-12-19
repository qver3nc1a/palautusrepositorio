const startForm = document.querySelector("#start-form");
const setup = document.querySelector("#setup");
const game = document.querySelector("#game");
const setupError = document.querySelector("#setup-error");
const gameError = document.querySelector("#game-error");
const prompt = document.querySelector("#prompt");
const roundResult = document.querySelector("#round-result");
const moveButtons = [...document.querySelectorAll(".move-button")];
const changeModeButton = document.querySelector("#change-mode");

let sessionId = null;
let mode = null;
let firstMove = null;
let requestInProgress = false;
let gameOver = false;

const resultMessages = {
  voitto: "Loistava siirto — voitit kierroksen!",
  tappio: "Vastustaja vei tämän kierroksen.",
  tasapeli: "Tasapeli — taika pysyy tasoissa.",
};

async function postJson(path, data) {
  const response = await fetch(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  const payload = await response.json();

  if (!response.ok) {
    throw new Error(payload.error || "Pyyntö ei onnistunut. Kokeile uudelleen.");
  }
  return payload;
}

function showSetupError(message) {
  setupError.textContent = message;
}

function setMovesDisabled(disabled) {
  moveButtons.forEach((button) => {
    button.disabled = disabled;
  });
}

function showResult(round) {
  const result = resultMessages[round.result];
  const winner = mode === "a"
    ? round.result === "voitto"
      ? "Pelaaja 1 voittaa kierroksen."
      : round.result === "tappio"
        ? "Pelaaja 2 voittaa kierroksen."
        : result
    : result;
  const gameWinner = mode === "a"
    ? round.score.ekan_pisteet > round.score.tokan_pisteet
      ? "Pelaaja 1 voittaa pelin!"
      : "Pelaaja 2 voittaa pelin!"
    : round.score.ekan_pisteet > round.score.tokan_pisteet
      ? "Voitit pelin!"
      : "Vastustaja voittaa pelin!";

  prompt.textContent = `${round.playerMoveName} vastaan ${round.opponentMoveName}`;
  roundResult.textContent = round.gameOver ? gameWinner : winner;
  roundResult.dataset.result = round.result;
  document.querySelector("#player-score").textContent = round.score.ekan_pisteet;
  document.querySelector("#opponent-score").textContent = round.score.tokan_pisteet;
  document.querySelector("#draw-score").textContent = round.score.tasapelit;
  gameOver = round.gameOver;
  setMovesDisabled(gameOver);
}

async function submitRound(move) {
  requestInProgress = true;
  setMovesDisabled(true);
  gameError.textContent = "";
  roundResult.textContent = "Kohtalo kääntää korttinsa...";

  try {
    const data = { sessionId, move };
    if (mode === "a") {
      data.move = firstMove;
      data.opponentMove = move;
    }
    const round = await postJson("/api/move", data);
    showResult(round);
    firstMove = null;
  } catch (error) {
    gameError.textContent = error.message;
    if (mode === "a" && firstMove) {
      prompt.textContent = "Pelaaja 2, valitse siirtosi";
      roundResult.textContent = "Pelaaja 1:n siirto odottaa vastusta.";
    } else {
      prompt.textContent = "Valitse siirtosi";
      roundResult.textContent = "Kokeillaan vielä kerran.";
    }
  } finally {
    requestInProgress = false;
    setMovesDisabled(gameOver);
  }
}

startForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  showSetupError("");
  const submitButton = startForm.querySelector("button[type=submit]");
  submitButton.disabled = true;

  try {
    mode = new FormData(startForm).get("mode");
    const session = await postJson("/api/games", { mode });
    sessionId = session.sessionId;
    firstMove = null;
    gameOver = false;
    setMovesDisabled(false);
    document.querySelector("#mode-name").textContent =
      document.querySelector(`input[name=mode][value="${mode}"]`)
        .closest(".mode-option")
        .querySelector("strong").textContent;
    document.querySelector("#player-label").textContent =
      mode === "a" ? "Pelaaja 1" : "Sinä";
    document.querySelector("#opponent-label").textContent =
      mode === "a" ? "Pelaaja 2" : "Vastustaja";
    document.querySelector("#player-score").textContent = "0";
    document.querySelector("#opponent-score").textContent = "0";
    document.querySelector("#draw-score").textContent = "0";
    document.querySelector("#round-result").textContent = "Kohtalo odottaa...";
    document.querySelector("#round-result").removeAttribute("data-result");
    document.querySelector("#prompt").textContent = "Valitse siirtosi";
    gameError.textContent = "";
    setup.hidden = true;
    game.hidden = false;
  } catch (error) {
    showSetupError(error.message);
  } finally {
    submitButton.disabled = false;
  }
});

moveButtons.forEach((button) => {
  button.addEventListener("click", async () => {
    if (!sessionId || requestInProgress || gameOver) {
      return;
    }

    const move = button.dataset.move;
    if (mode === "a" && !firstMove) {
      firstMove = move;
      prompt.textContent = "Pelaaja 2, valitse siirtosi";
      roundResult.textContent = "Pelaaja 1:n siirto odottaa vastusta.";
      return;
    }
    await submitRound(move);
  });
});

changeModeButton.addEventListener("click", () => {
  sessionId = null;
  mode = null;
  firstMove = null;
  gameOver = false;
  setup.hidden = false;
  game.hidden = true;
  setupError.textContent = "";
});
