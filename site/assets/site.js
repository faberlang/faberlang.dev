/* Faber Silicon — Minimal static site interactivity (zero dependencies) */
(function () {
  // 1. Light / Dark theme toggle (persisted, respects OS default when unset)
  const root = document.documentElement;
  const saved = localStorage.getItem('faber-theme');
  if (saved === 'light' || saved === 'dark') {
    root.setAttribute('data-theme', saved);
  }

  function currentTheme() {
    const attr = root.getAttribute('data-theme');
    if (attr === 'light' || attr === 'dark') return attr;
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }

  function syncThemeButton() {
    document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
      const mode = currentTheme();
      btn.textContent = mode === 'dark' ? 'Light' : 'Dark';
      btn.setAttribute('aria-label', 'Switch to ' + (mode === 'dark' ? 'light' : 'dark') + ' theme');
    });
  }

  document.addEventListener('click', (e) => {
    const menuBtn = e.target.closest('[data-menu-toggle]');
    if (menuBtn) {
      const header = menuBtn.closest('.topbar');
      if (header) {
        const open = header.classList.toggle('nav-open');
        menuBtn.setAttribute('aria-expanded', String(open));
        menuBtn.textContent = open ? 'Close' : 'Menu';
      }
      return;
    }

    const toggle = e.target.closest('[data-theme-toggle]');
    if (toggle) {
      const next = currentTheme() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('faber-theme', next);
      syncThemeButton();
      return;
    }

    // 2. Copy buttons
    const copyBtn = e.target.closest('[data-copy]');
    if (copyBtn) {
      const text = copyBtn.getAttribute('data-copy');
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(text).then(() => {
        const prev = copyBtn.textContent;
        copyBtn.textContent = 'Copied';
        copyBtn.setAttribute('data-copied', 'true');
        setTimeout(() => {
          copyBtn.textContent = prev;
          copyBtn.removeAttribute('data-copied');
        }, 1400);
      });
      return;
    }

    // 3. Generic tab groups ([data-tab-group])
    const tabBtn = e.target.closest('[data-tab-target]');
    if (tabBtn) {
      const group = tabBtn.closest('[data-tab-group]');
      if (!group) return;
      const targetId = tabBtn.getAttribute('data-tab-target');
      group.querySelectorAll('[data-tab-target]').forEach((b) => {
        const active = b === tabBtn;
        b.setAttribute('aria-selected', String(active));
        b.setAttribute('data-active', String(active));
      });
      group.querySelectorAll('[data-tab-panel]').forEach((panel) => {
        panel.hidden = panel.getAttribute('data-tab-panel') !== targetId;
      });
      const cmdNote = tabBtn.getAttribute('data-cmd-note');
      const noteEl = group.querySelector('[data-cmd-target]');
      if (cmdNote && noteEl) noteEl.textContent = cmdNote;
    }
  });

  syncThemeButton();
})();
