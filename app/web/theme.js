// Loaded synchronously in <head> so the saved theme applies before first paint.
(function () {
  let theme = null;
  try { theme = localStorage.getItem('tic-theme'); } catch { /* storage unavailable */ }
  if (theme !== 'light' && theme !== 'dark') theme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  document.documentElement.dataset.theme = theme;
})();
