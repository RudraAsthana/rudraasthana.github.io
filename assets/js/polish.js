(function () {
  const prefersReduced =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // 1. Secret DevTools Colophon
  console.log(
    "%c RUDRA ASTHANA %c Plain-text archive built in Lucknow. Zero trackers. Press [T] to toggle theme. ",
    "background:#F5C518;color:#141413;font-weight:800;padding:3px 6px;border:1px solid #141413;",
    "background:#141413;color:#FAF9F5;padding:3px 6px;border:1px solid #141413;"
  );

  // Shared corner toast helper
  let toastEl = null;
  let toastTimer = null;
  function showToast(msg) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "polish-toast";
      toastEl.setAttribute("role", "status");
      toastEl.setAttribute("aria-live", "polite");
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add("is-visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("is-visible"), 1200);
  }

  // 2. Reading Progress Bar (only on long-form article pages)
  const article = document.querySelector("article.tufte-article");
  if (article) {
    const bar = document.createElement("div");
    bar.className = "reading-progress";
    bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);

    const updateBar = () => {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const pct = docHeight > 0 ? Math.min(100, Math.max(0, (window.scrollY / docHeight) * 100)) : 0;
      bar.style.width = pct.toFixed(2) + "%";
    };
    window.addEventListener("scroll", updateBar, { passive: true });
    window.addEventListener("resize", updateBar, { passive: true });
    updateBar();
  }

  // 3. Code Block COPY Buttons inside articles & guides
  document.querySelectorAll(".tufte-body pre").forEach((pre) => {
    const code = pre.querySelector("code");
    if (!code || pre.parentElement.classList.contains("code-block-wrap")) return;

    const wrap = document.createElement("div");
    wrap.className = "code-block-wrap";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);

    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "code-copy-btn";
    btn.textContent = "Copy";
    btn.setAttribute("aria-label", "Copy code snippet");

    btn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(code.innerText);
        btn.textContent = "Copied";
        btn.classList.add("is-copied");
        setTimeout(() => {
          btn.textContent = "Copy";
          btn.classList.remove("is-copied");
        }, 1500);
      } catch (e) {
        btn.textContent = "Error";
      }
    });
    wrap.appendChild(btn);
  });

  // 4. Clickable Heading Anchors (#) inside essays & guides
  document.querySelectorAll(".tufte-body h2[id], .tufte-body h3[id]").forEach((heading) => {
    if (heading.querySelector(".heading-anchor")) return;
    const a = document.createElement("a");
    a.className = "heading-anchor";
    a.href = "#" + heading.id;
    a.textContent = "#";
    a.setAttribute("aria-label", "Copy link to " + heading.textContent.trim());

    a.addEventListener("click", async (ev) => {
      ev.preventDefault();
      const url = window.location.origin + window.location.pathname + "#" + heading.id;
      history.replaceState(null, "", "#" + heading.id);
      try {
        await navigator.clipboard.writeText(url);
        a.textContent = "Copied";
        a.classList.add("is-copied");
        setTimeout(() => {
          a.textContent = "#";
          a.classList.remove("is-copied");
        }, 1200);
      } catch (e) {}
    });
    heading.appendChild(a);
  });

  // 5. Quiet Back-to-Top Extruded Chip
  const topBtn = document.createElement("button");
  topBtn.type = "button";
  topBtn.className = "back-to-top";
  topBtn.textContent = "^ Top";
  topBtn.setAttribute("aria-label", "Scroll back to top");
  topBtn.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: prefersReduced ? "auto" : "smooth" });
  });
  document.body.appendChild(topBtn);

  const toggleTopBtn = () => {
    topBtn.classList.toggle("is-visible", window.scrollY > 450);
  };
  window.addEventListener("scroll", toggleTopBtn, { passive: true });
  toggleTopBtn();

  // 6. Keyboard Shortcut: [T] toggles Dark / Light Mode
  document.addEventListener("keydown", (ev) => {
    if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
    if (ev.target && (/INPUT|TEXTAREA|SELECT/.test(ev.target.tagName) || ev.target.isContentEditable)) {
      return;
    }
    if (ev.key && ev.key.toLowerCase() === "t") {
      const themeBtn = document.querySelector(
        '#theme-toggle, .theme-toggle, button[aria-label*="theme" i], button[aria-label*="mode" i]'
      );
      if (themeBtn) {
        themeBtn.click();
        const isDark = document.documentElement.getAttribute("data-theme") === "dark";
        showToast(isDark ? "Dark Mode" : "Light Mode");
      }
    }
  });
})();