const root = document.documentElement;
const themeToggle = document.querySelector('[data-theme-toggle]');
const storageKey = 'material-web-theme';

const savedTheme = localStorage.getItem(storageKey);
if (savedTheme) {
  root.setAttribute('data-theme', savedTheme);
}

themeToggle?.addEventListener('click', () => {
  const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
  root.setAttribute('data-theme', next);
  localStorage.setItem(storageKey, next);
});

const mobileToggle = document.querySelector('[data-mobile-toggle]');
const mobileNav = document.querySelector('[data-mobile-nav]');
mobileToggle?.addEventListener('click', () => {
  mobileNav?.classList.toggle('is-open');
});

const overlay = document.querySelector('[data-search-overlay]');
const openSearch = document.querySelector('[data-open-search]');
const closeSearch = document.querySelector('[data-close-search]');
const searchInput = document.querySelector('[data-search-input]');
const searchResults = document.querySelector('[data-search-results]');
let searchIndex = [];

async function ensureSearchIndex() {
  if (searchIndex.length) return;
  try {
    const response = await fetch('/assets/search-index.json');
    searchIndex = await response.json();
  } catch (error) {
    console.error('Failed to load search index', error);
  }
}

function renderResults(items) {
  if (!searchResults) return;
  if (!items.length) {
    searchResults.innerHTML = '<div class="search-result"><strong>No results</strong><p>Try a different keyword.</p></div>';
    return;
  }
  searchResults.innerHTML = items.map(item => `
    <a class="search-result" href="${item.url}">
      <strong>${item.title}</strong>
      <p>${item.description || item.content.slice(0, 140)}</p>
    </a>
  `).join('');
}

openSearch?.addEventListener('click', async () => {
  await ensureSearchIndex();
  overlay?.removeAttribute('hidden');
  renderResults(searchIndex.slice(0, 6));
  searchInput?.focus();
});

closeSearch?.addEventListener('click', () => overlay?.setAttribute('hidden', ''));
overlay?.addEventListener('click', event => {
  if (event.target === overlay) overlay.setAttribute('hidden', '');
});

searchInput?.addEventListener('input', () => {
  const value = searchInput.value.trim().toLowerCase();
  if (!value) {
    renderResults(searchIndex.slice(0, 6));
    return;
  }
  const results = searchIndex
    .filter(item => `${item.title} ${item.description} ${item.content}`.toLowerCase().includes(value))
    .slice(0, 8);
  renderResults(results);
});
