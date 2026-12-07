async function sendForm(form, targetId) {
  const target = document.getElementById(targetId);
  target.textContent = "Thinking…";
  try {
    const response = await fetch(form.dataset.url, {method:"POST", body:new FormData(form)});
    const data = await response.json();
    target.textContent = data.message || data.answer || data.hint || "Request completed.";
    if (data.score !== undefined) document.getElementById("score").textContent = data.score;
    if (data.ok && form.id === "puzzle-form") {
      const input = form.querySelector("input");
      input.disabled = true;
      form.querySelector("button").disabled = true;
    }
  } catch (error) { target.textContent = "Something went wrong. Please try again."; }
}
document.addEventListener("DOMContentLoaded", () => {
  const puzzle = document.getElementById("puzzle-form");
  if (puzzle) puzzle.addEventListener("submit", e => {e.preventDefault(); sendForm(puzzle, "puzzle-message");});
  document.querySelectorAll(".collect-btn").forEach(button => button.addEventListener("click", async () => {
    const form = new FormData(); form.append("index", button.dataset.index);
    try {
      const res = await fetch(location.pathname + "/evidence", {method:"POST", body:form});
      const data = await res.json();
      if (data.ok) {button.textContent="Collected ✓";button.disabled=true;document.getElementById("score").textContent=data.score;}
      else alert(data.message);
    } catch { alert("Could not collect evidence. Try again."); }
  }));
  const hint = document.getElementById("hint-btn");
  if (hint) hint.addEventListener("click", async () => {
    const out = document.getElementById("hint-output"); out.textContent="Finding a hint…";
    try {const res=await fetch(hint.dataset.url,{method:"POST"});const data=await res.json();out.textContent=data.hint || "No hint available.";}
    catch {out.textContent="Hint service unavailable. Review the timeline clues.";}
  });
  const chat = document.getElementById("chat-form");
  if (chat) chat.addEventListener("submit", e => {e.preventDefault();sendForm(chat,"chat-output");chat.reset();});
});
