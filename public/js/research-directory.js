for (const tile of document.querySelectorAll(".problem-tile")) {
  const panel = tile.querySelector(".tile-subproblems");
  const status = tile.querySelector(".tile-status");
  const url = tile.querySelector(".tile-content > a").href;
  let loaded = false;
  let loading = false;

  tile.addEventListener("toggle", async () => {
    if (!tile.open || loaded || loading) return;
    loading = true;
    status.textContent = "Loading subproblems…";

    try {
      const response = await fetch(url);
      if (!response.ok) throw new Error("Problem page unavailable");
      const page = new DOMParser().parseFromString(await response.text(), "text/html");
      const subproblems = page.querySelectorAll("main > .subproblem, main > .subproblems > .subproblem");
      if (!subproblems.length) throw new Error("No subproblems found");

      for (const subproblem of subproblems) {
        for (const link of subproblem.querySelectorAll("a[href]")) {
          link.href = new URL(link.getAttribute("href"), response.url).href;
        }
        panel.append(subproblem);
      }

      loaded = true;
      status.textContent = "";
    } catch {
      status.textContent = "Could not load subproblems here. Reopen this tile to retry or use the dedicated page.";
    } finally {
      loading = false;
    }
  });
}
