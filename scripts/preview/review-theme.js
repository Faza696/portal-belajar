(() => {
  const preference = matchMedia('(prefers-color-scheme: dark)');
  const url = new URL(location.href);
  function apply(theme) {
    document.documentElement.dataset.theme = theme;
    document.documentElement.classList.toggle('dark', theme === 'dark');
    const button = document.querySelector('[data-theme-toggle]');
    if (button) button.textContent = theme === 'dark' ? 'Tema terang' : 'Tema gelap';
  }
  function theme() {
    const selected = url.searchParams.get('theme');
    return selected === 'dark' || selected === 'light' ? selected : preference.matches ? 'dark' : 'light';
  }
  apply(theme());
  document.addEventListener('DOMContentLoaded', () => {
    apply(theme());
    document.querySelector('[data-theme-toggle]').addEventListener('click', () => {
      const selected = theme() === 'dark' ? 'light' : 'dark';
      url.searchParams.set('theme', selected);
      history.replaceState(null, '', url);
      apply(selected);
    });
    document.addEventListener('click', (event) => {
      const link = event.target.closest('a[href$=".html"]');
      const selected = url.searchParams.get('theme');
      if (link && selected) {
        const destination = new URL(link.href);
        destination.searchParams.set('theme', selected);
        link.href = destination.href;
      }
    });
  });
})();
