/* ============================================================
   FOOD CITY — Main JavaScript
   ============================================================ */
'use strict';

// ── Header scroll
const siteHeader = document.getElementById('siteHeader');
if (siteHeader) {
    const hs = () => siteHeader.classList.toggle('scrolled', window.scrollY > 50);
    window.addEventListener('scroll', hs, { passive: true });
    hs();
}

// ── Language switcher dropdown (desktop)
const langSwitcher  = document.getElementById('langSwitcher');
const langToggle    = document.getElementById('langToggle');
const langCurrentEl = document.getElementById('langCurrent');
const LANG_LABELS   = { ky: 'КЫ', uz: 'ЎЗ', ru: 'РУ' };

if (langToggle) {
    langToggle.addEventListener('click', e => {
        e.stopPropagation();
        langSwitcher.classList.toggle('open');
    });
    document.addEventListener('click', e => {
        if (langSwitcher && !langSwitcher.contains(e.target))
            langSwitcher.classList.remove('open');
    });
}

function updateLangLabel(lang) {
    if (langCurrentEl) langCurrentEl.textContent = LANG_LABELS[lang] || 'КЫ';
}

// Wrap i18n setLang after it loads
document.addEventListener('DOMContentLoaded', () => {
    const saved = localStorage.getItem('fc_lang') || 'ky';
    updateLangLabel(saved);

    // Patch setLang to also update UI
    if (typeof window.setLang === 'function') {
        const orig = window.setLang;
        window.setLang = function(lang) {
            orig(lang);
            updateLangLabel(lang);
            if (langSwitcher) langSwitcher.classList.remove('open');
            // sync mob buttons
            document.querySelectorAll('.mob-lang-btn').forEach(b =>
                b.classList.toggle('active', b.dataset.lang === lang));
        };
    }
});

// ── Mobile hamburger
const mobMenuBtn = document.getElementById('mobMenuBtn');
const mobNav     = document.getElementById('mobNav');
if (mobMenuBtn && mobNav) {
    mobMenuBtn.addEventListener('click', () => {
        const open = mobNav.classList.toggle('open');
        mobMenuBtn.classList.toggle('open', open);
    });
    mobNav.querySelectorAll('.mob-nav-link').forEach(l => {
        l.addEventListener('click', () => {
            mobNav.classList.remove('open');
            mobMenuBtn.classList.remove('open');
        });
    });
}

// ── Intersection observer — animate on scroll
const cards = document.querySelectorAll('.category-card, .popular-card, .menu-card');
if (cards.length) {
    const obs = new IntersectionObserver(entries => {
        entries.forEach(e => {
            if (e.isIntersecting) {
                e.target.style.animationPlayState = 'running';
                obs.unobserve(e.target);
            }
        });
    }, { threshold: 0.08 });
    cards.forEach(c => { c.style.animationPlayState = 'paused'; obs.observe(c); });
}

// ── Smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
        const t = document.querySelector(a.getAttribute('href'));
        if (t) { e.preventDefault(); t.scrollIntoView({ behavior: 'smooth' }); }
    });
});

// ── Auto-scroll active cat nav btn
const activeBtn = document.querySelector('.cat-nav-btn.active');
if (activeBtn) activeBtn.scrollIntoView({ behavior: 'instant', inline: 'center' });

// ── Image fallback
document.querySelectorAll('img[loading="lazy"]').forEach(img => {
    img.addEventListener('error', function() {
        this.style.display = 'none';
        const p = document.createElement('div');
        p.className = 'img-placeholder large';
        p.textContent = '🍽️';
        this.parentNode.appendChild(p);
    });
});

// ── Touch scale on mobile cards
document.querySelectorAll('.category-card').forEach(c => {
    c.addEventListener('touchstart', () => c.style.transform = 'scale(0.97)', { passive: true });
    c.addEventListener('touchend',   () => c.style.transform = '',             { passive: true });
});

console.log('%c🍽️ Food City %cv2.0', 'color:#f0c040;font-weight:bold;', 'color:#9a8870;');
