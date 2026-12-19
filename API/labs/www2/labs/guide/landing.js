// Older links selected an operating system or question on the original Scenario 0 page.
function restoreBookmark() {
  if (["#choose", "#what-you-ll-ask-qwen4"].includes(location.hash)) {
    location.replace("scenario-0/" + location.hash);
  }
}
restoreBookmark();
window.addEventListener("hashchange", restoreBookmark);

const outline = document.getElementById("outline");
const button = document.createElement("button");
button.setAttribute("aria-controls", outline.id);
const narrow = matchMedia("(max-width:48rem)");
function displayLinks(visible) {
  button.setAttribute("aria-expanded", String(visible));
  button.textContent = visible ? "Hide directory links −" : "Show directory links +";
  outline.hidden = !visible;
}
button.addEventListener("click", () => displayLinks(outline.hidden));
narrow.addEventListener("change", () => displayLinks(!narrow.matches));
outline.before(button);
displayLinks(!narrow.matches);
