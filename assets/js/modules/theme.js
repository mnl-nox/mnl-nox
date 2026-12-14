const STORAGE_KEY = 'mnl-nox-theme';

function readStoredTheme() {
  try {
    const value = localStorage.getItem(STORAGE_KEY);
    return value === 'light' || value === 'dark' ? value : null;
  } catch {
    return null;
  }
}

function getPreferredTheme() {
  return window.matchMedia?.('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
}

export function initTheme() {
  const root = document.documentElement;
  const toggle = document.getElementById('themeToggle');
  const themeColorMeta = document.getElementById('themeColorMeta');

  const apply = (theme) => {
    const light = theme === 'light';
    root.dataset.theme = theme;
    if (toggle) {
      toggle.textContent = light ? '☾ TEMA ESCURO' : '☼ TEMA CLARO';
      toggle.setAttribute('aria-label', light ? 'Ativar tema escuro' : 'Ativar tema claro');
      toggle.setAttribute('aria-pressed', String(light));
      toggle.title = light ? 'Ativar tema escuro' : 'Ativar tema claro';
    }
    themeColorMeta?.setAttribute('content', light ? '#f7f8f6' : '#101411');
  };

  apply(readStoredTheme() ?? getPreferredTheme());
  toggle?.addEventListener('click', () => {
    const next = root.dataset.theme === 'light' ? 'dark' : 'light';
    apply(next);
    try { localStorage.setItem(STORAGE_KEY, next); } catch { /* Storage may be unavailable. */ }
  });
}
