// M6 Fornyelse - Interaktiv Applikasjonslogikk

let isDragging = false;

// Skillelinje (Slider) Drag Logikk
function initSlider() {
  const sliderContainer = document.getElementById('sliderContainer');
  const sliderHandle = document.getElementById('sliderHandle');
  const beforeWrapper = document.getElementById('beforeWrapper');
  const imgBefore = document.getElementById('imgBefore');

  if (!sliderContainer || !sliderHandle || !beforeWrapper || !imgBefore) return;

  function moveSlider(clientX) {
    const rect = sliderContainer.getBoundingClientRect();
    let x = clientX - rect.left;
    if (x < 0) x = 0;
    if (x > rect.width) x = rect.width;

    const percent = (x / rect.width) * 100;
    beforeWrapper.style.width = `${percent}%`;
    sliderHandle.style.left = `${percent}%`;
    imgBefore.style.width = `${rect.width}px`;
  }

  sliderHandle.addEventListener('mousedown', (e) => {
    isDragging = true;
    e.preventDefault();
  });

  window.addEventListener('mouseup', () => { isDragging = false; });
  window.addEventListener('mousemove', (e) => {
    if (!isDragging) return;
    moveSlider(e.clientX);
  });

  sliderContainer.addEventListener('click', (e) => {
    if (e.target.closest('.slider-handle-button')) return;
    moveSlider(e.clientX);
  });

  sliderHandle.addEventListener('touchstart', () => { isDragging = true; });
  window.addEventListener('touchend', () => { isDragging = false; });
  window.addEventListener('touchmove', (e) => {
    if (!isDragging || !e.touches[0]) return;
    moveSlider(e.touches[0].clientX);
  });

  window.addEventListener('resize', () => {
    const rect = sliderContainer.getBoundingClientRect();
    if (imgBefore) imgBefore.style.width = `${rect.width}px`;
  });

  const rect = sliderContainer.getBoundingClientRect();
  imgBefore.style.width = `${rect.width}px`;
}

// Bytte Visningsmodus (Skillelinje vs Side-ved-side)
function setViewMode(mode) {
  const sliderContainer = document.getElementById('sliderContainer');
  const sideContainer = document.getElementById('sideContainer');
  const btnSlider = document.getElementById('btnSliderView');
  const btnSide = document.getElementById('btnSideView');
  const imgBefore = document.getElementById('imgBefore');

  if (mode === 'slider') {
    if (sliderContainer) sliderContainer.style.display = 'block';
    if (sideContainer) sideContainer.style.display = 'none';
    if (btnSlider) btnSlider.classList.add('active');
    if (btnSide) btnSide.classList.remove('active');
    if (sliderContainer && imgBefore) {
      const rect = sliderContainer.getBoundingClientRect();
      imgBefore.style.width = `${rect.width}px`;
    }
  } else {
    if (sliderContainer) sliderContainer.style.display = 'none';
    if (sideContainer) sideContainer.style.display = 'grid';
    if (btnSide) btnSide.classList.add('active');
    if (btnSlider) btnSlider.classList.remove('active');
  }
}

// Varselmeldinger (Toasts)
function showToast(message) {
  const toast = document.getElementById('toastNotification');
  if (!toast) return;
  toast.textContent = message;
  toast.classList.add('show');
  setTimeout(() => {
    toast.classList.remove('show');
  }, 3000);
}

// Tema Håndtering (Dark / Light mode som følger maskin/bruker innstilling)
function getEffectiveTheme() {
  const savedTheme = localStorage.getItem('m6_theme');
  if (savedTheme === 'light' || savedTheme === 'dark') {
    return savedTheme;
  }
  const attrTheme = document.documentElement.getAttribute('data-theme');
  if (attrTheme === 'light' || attrTheme === 'dark') {
    return attrTheme;
  }
  return window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
}

function applyTheme(theme) {
  const normalized = theme === 'light' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', normalized);
  if (document.body) {
    document.body.classList.toggle('light-mode', normalized === 'light');
    document.body.setAttribute('data-theme', normalized);
  }
}

function initTheme() {
  const savedTheme = localStorage.getItem('m6_theme');
  if (savedTheme === 'light' || savedTheme === 'dark') {
    applyTheme(savedTheme);
  } else {
    applyTheme(window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
  }
  updateThemeButtonUI();

  // Lytt til maskinens/systemets endring i fargetema
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
    if (!localStorage.getItem('m6_theme')) {
      applyTheme(e.matches ? 'dark' : 'light');
      updateThemeButtonUI();
    }
  });
}

function toggleTheme() {
  const current = getEffectiveTheme();
  const newTheme = current === 'dark' ? 'light' : 'dark';

  applyTheme(newTheme);
  localStorage.setItem('m6_theme', newTheme);
  updateThemeButtonUI();
}

function updateThemeButtonUI() {
  const btns = [
    document.getElementById('themeToggleBtn'),
    document.getElementById('themeToggle')
  ].filter(Boolean);
  if (!btns.length) return;

  const isDark = getEffectiveTheme() === 'dark';

  btns.forEach((btn) => {
    if (isDark) {
      btn.innerHTML = `<i data-lucide="sun" style="width:14px; height:14px; vertical-align:-1px;" aria-hidden="true"></i> Lys Modus`;
      btn.setAttribute('aria-label', 'Bytt til lys modus');
      btn.setAttribute('aria-pressed', 'false');
    } else {
      btn.innerHTML = `<i data-lucide="moon" style="width:14px; height:14px; vertical-align:-1px;" aria-hidden="true"></i> Mørk Modus`;
      btn.setAttribute('aria-label', 'Bytt til mørk modus');
      btn.setAttribute('aria-pressed', 'true');
    }
  });
  if (window.lucide) lucide.createIcons();
}

// Kjøres umiddelbart for å forhindre blink ved lasting
initTheme();

// Lightbox Fullskjerm Håndtering & ESC-tast
function closeLightbox() {
  const modal = document.getElementById('lightboxModal');
  if (modal) modal.style.display = 'none';
}

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' || e.key === 'Esc') {
    closeLightbox();
  }
});

// Ved Sidelasting
document.addEventListener('DOMContentLoaded', () => {
  applyTheme(getEffectiveTheme());
  initSlider();
  updateThemeButtonUI();
});


