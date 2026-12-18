const legacyRoutes = document.currentScript.dataset.legacyRoutes?.split(" ");

function revealTask() {
  const id = location.hash.slice(1);
  const legacy = legacyRoutes && /^(?:task|track)-(\d+)(?:-|$)/.exec(id);
  const route = legacy && legacyRoutes[Number(legacy[1]) - 1];
  if (route) {
    location.replace(route + (id.startsWith("task-") ? location.hash : ""));
    return;
  }

  const target = document.getElementById(id);
  if (!target) return;
  let disclosure = target.closest("details");
  if (!disclosure) return;
  while (disclosure) {
    disclosure.open = true;
    disclosure = disclosure.parentElement.closest("details");
  }
  target.scrollIntoView();
}

revealTask();
window.addEventListener("hashchange", revealTask);
