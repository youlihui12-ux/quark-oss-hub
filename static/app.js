(function () {
  const toastEl = document.getElementById("toast");
  let toastTimer = null;

  function showToast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("show"), 2600);
  }

  // Copy-to-clipboard for Quark commands / extract codes / WeChat keywords
  document.querySelectorAll(".copy-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const text = btn.getAttribute("data-copy") || "";
      const label = btn.getAttribute("data-label") || "已复制到剪贴板";
      if (!text) return;
      try {
        await navigator.clipboard.writeText(text);
        showToast(label);
      } catch (_) {
        const ta = document.createElement("textarea");
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        document.body.removeChild(ta);
        showToast(label);
      }
    });
  });

  // Instant client-side search on homepage
  const input = document.getElementById("toolSearchInput");
  const grid = document.getElementById("toolGrid");
  const countEl = document.getElementById("searchCount");
  const emptyEl = document.getElementById("emptyState");

  if (input && grid) {
    const cards = Array.from(grid.querySelectorAll(".tool-card"));
    input.addEventListener("input", () => {
      const q = input.value.trim().toLowerCase();
      let visible = 0;
      cards.forEach((card) => {
        const hay = card.getAttribute("data-search") || "";
        const match = !q || hay.includes(q);
        card.style.display = match ? "" : "none";
        if (match) visible += 1;
      });
      if (countEl) countEl.textContent = `匹配 ${visible} 款`;
      if (emptyEl) emptyEl.hidden = visible > 0;
    });
  }
})();
