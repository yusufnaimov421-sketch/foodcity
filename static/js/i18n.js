/* ============================================================
   FOOD CITY — i18n v3
   Kategoriya va taomlar nomlari tilga qarab o'zgaradi
   ============================================================ */

// ── UI matnlari ──────────────────────────────────────────────
const UI = {
  ky: {
    home:'Башкы бет', qr_code:'QR Код',
    welcome:'Кош келиңиздер',
    hero_sub:'Чыгыштын сулуулугун заманбап даам менен айкалыштырдык',
    see_menu:'Менюну көрүү',
    recommended:'⭐ Сунуштайбыз', popular:'Популярдуу Тамактар',
    menu_label:'🍽️ Меню', categories:'Категориялар',
    cat_desc:'Керектүү бөлүмдү тандап, тамактар менен таанышыңыз',
    dishes:'тамак',
    qr_conv:'📱 Ыңгайлуу',
    qr_title:'QR Код аркылуу менюну бөлүшүңүз',
    qr_desc:'Столго QR код коюңуз — меймандар сканерлешти жана меню даяр! Официант келип заказды кабыл алат.',
    qr_btn:'QR Код Түзүү →', qr_scan:'Скандаңыз →',
    menu_empty:'Меню азырынча бош', menu_soon:'Жакында жаңы тамактар кошулат!',
    back_home:'🏠 Башкы бет',
    dishes_found:'тамак табылды',
    all:'Баары', top:'⭐ Популярдуу', new_badge:'🆕 Жаңы',
    no_items:'Бул категорияда тамактар жок', no_items_s:'Жакында жаңылыктар кошулат!',
    other_cats:'Башка категориялар',
    no_filter:'Натыйжа табылган жок', no_filter_s:'Бул чыпка боюнча тамактар жок',
    show_all:'Баарын көрсөтүү',
    badge_new:'Жаңы', badge_top:'⭐ Топ',
    qr_page_tag:'📱 QR Код', qr_page_h1:'Сайттын QR Коду',
    qr_page_sub:'Ушул QR кодду сканерлеп, менюга кириңиз',
    qr_site_lbl:'Сайттын дареги:', qr_copy:'📋', qr_copied:'✓ Көчүрүлдү!',
    qr_dl:'⬇ PNG форматында жүктөп алуу', qr_print:'🖨 Басып чыгаруу',
    qr_how:'📋 Колдонуу нускамасы',
    qr_s1:'QR кодду жогорудагы баскыч аркылуу жүктөп алыңыз',
    qr_s2:'Принтер менен чыгарыңыз (A4 же A5)',
    qr_s3:'Ар бир столдун үстүнө коюңуз',
    qr_s4:'Меймандар телефон камерасы менен сканерлешет — меню ачылат',
    qr_s5:'Официант жанына келип заказды оозеки кабыл алат',
    qr_tip:'Кеңеш: Сайттын дареги өзгөрбөсө, QR код да өзгөрбөйт.',
    qr_print_n:'🖨 Басып чыгаруу баскычы басылганда фақат QR код чыгат.',
    qr_name:'Food City', qr_digi:'Санарип Меню',
    scan_label:'Менюну көрүү үчүн сканерлеңиз',
    tagline:'Ар бир тамак — сезим, ар бир учур — эскерүү.',
    address:'📍 Кыргызстан, Ош обл., Өзгөн ш.',
    phone:'📞+996 556 04 81 81', hours:'🕐 08:00 — 00:00',
    copyright:'© 2024 Food City. Бардык укуктар корголгон.',
    som:'сом', dona_word:'дана',
  },
  uz: {
    home:'Бош саҳифа', qr_code:'QR Код',
    welcome:'Хуш Келибсиз',
    hero_sub:'Шарқнинг гўзаллигини замонавий таъм билан уйғунлаштирдик',
    see_menu:'Менюни Кўриш',
    recommended:'⭐ Тавсия этамиз', popular:'Машҳур Таомлар',
    menu_label:'🍽️ Меню', categories:'Категориялар',
    cat_desc:'Керакли бўлимни танланг ва таомлар билан танишинг',
    dishes:'та таом',
    qr_conv:'📱 Қулай',
    qr_title:'QR Код орқали менюни улашинг',
    qr_desc:'Столга QR код қўйинг — меҳмонлар сканерлашди ва меню тайёр! Официант келиб буюртмани қабул қилади.',
    qr_btn:'QR Код Яратиш →', qr_scan:'Скан қилинг →',
    menu_empty:'Меню ҳозирча бўш', menu_soon:'Тез орада янги таомлар қўшилади!',
    back_home:'🏠 Бош саҳифа',
    dishes_found:'та таом топилди',
    all:'Барчаси', top:'⭐ Машҳур', new_badge:'🆕 Янги',
    no_items:'Бу категорияда таомлар йўқ', no_items_s:'Тез орада янгиликлар қўшилади!',
    other_cats:'Бошқа категориялар',
    no_filter:'Натижа топилмади', no_filter_s:'Бу фильтр бўйича таомлар мавжуд эмас',
    show_all:'Ҳаммасини кўрсатиш',
    badge_new:'Янги', badge_top:'⭐ Топ',
    qr_page_tag:'📱 QR Код', qr_page_h1:'Сайт QR Коди',
    qr_page_sub:'Ушбу QR кодни сканерланг ва менюга киринг',
    qr_site_lbl:'Сайт манзили:', qr_copy:'📋', qr_copied:'✓ Нусха олинди!',
    qr_dl:'⬇ PNG форматида юклаб олиш', qr_print:'🖨 Чоп этиш',
    qr_how:'📋 Фойдаланиш кўрсатмаси',
    qr_s1:'QR кодни юқоридаги тугма орқали юклаб олинг',
    qr_s2:'Принтер ёрдамида чиқаринг (A4 ёки A5)',
    qr_s3:'Ҳар бир стол устига жойлаштиринг',
    qr_s4:'Меҳмонлар телефон камераси билан сканерлайди — меню очилади',
    qr_s5:'Официант ёнига келиб буюртмани оғзаки қабул қилади',
    qr_tip:'Маслаҳат: Сайт манзили ўзгармаса, QR код ҳам ўзгармайди.',
    qr_print_n:'🖨 Чоп этиш тугмаси босилганда фақат QR код чиқади.',
    qr_name:'Food City', qr_digi:'Рақамли Меню',
    scan_label:'Менюни кўриш учун сканерланг',
    tagline:'Ҳар бир таом — ҳис, ҳар бир лаҳза — хотира.',
    address:'📍 Қирғизистон, Ош вил., Ўзган ш.',
    phone:'📞+996 556 04 81 81', hours:'🕐 08:00 — 00:00',
    copyright:'© 2024 Food City. Барча ҳуқуқлар ҳимояланган.',
    som:'сўм', dona_word:'дона',
  },
  ru: {
    home:'Главная', qr_code:'QR Код',
    welcome:'Добро пожаловать',
    hero_sub:'Сочетаем восточный колорит с современным вкусом',
    see_menu:'Смотреть меню',
    recommended:'⭐ Рекомендуем', popular:'Популярные блюда',
    menu_label:'🍽️ Меню', categories:'Категории',
    cat_desc:'Выберите раздел и ознакомьтесь с нашими блюдами',
    dishes:'блюд',
    qr_conv:'📱 Удобно',
    qr_title:'Поделитесь меню через QR код',
    qr_desc:'Поместите QR код на стол — гости отсканируют и меню откроется! Официант подойдёт и примет заказ.',
    qr_btn:'Создать QR код →', qr_scan:'Сканируйте →',
    menu_empty:'Меню пока пустое', menu_soon:'Скоро появятся новые блюда!',
    back_home:'🏠 Главная',
    dishes_found:'блюд найдено',
    all:'Все', top:'⭐ Популярные', new_badge:'🆕 Новинки',
    no_items:'В этой категории нет блюд', no_items_s:'Скоро появятся новинки!',
    other_cats:'Другие категории',
    no_filter:'Ничего не найдено', no_filter_s:'По этому фильтру блюд нет',
    show_all:'Показать все',
    badge_new:'Новое', badge_top:'⭐ Топ',
    qr_page_tag:'📱 QR Код', qr_page_h1:'QR Код сайта',
    qr_page_sub:'Отсканируйте QR код, чтобы открыть меню',
    qr_site_lbl:'Адрес сайта:', qr_copy:'📋', qr_copied:'✓ Скопировано!',
    qr_dl:'⬇ Скачать PNG', qr_print:'🖨 Распечатать',
    qr_how:'📋 Инструкция',
    qr_s1:'Скачайте QR код по кнопке выше',
    qr_s2:'Распечатайте (формат A4 или A5)',
    qr_s3:'Разместите на каждом столе',
    qr_s4:'Гости сканируют телефоном — меню открывается',
    qr_s5:'Официант подойдёт и примет заказ устно',
    qr_tip:'Совет: Пока адрес сайта не меняется, QR код тоже остаётся прежним.',
    qr_print_n:'🖨 При нажатии "Распечатать" будет выведен только QR код.',
    qr_name:'Food City', qr_digi:'Цифровое Меню',
    scan_label:'Сканируйте для просмотра меню',
    tagline:'Каждое блюдо — это эмоция, каждый момент — воспоминание.',
    address:'📍 Кыргызстан, Ошская обл., г. Узген',
    phone:'📞+996 556 04 81 81', hours:'🕐 08:00 — 00:00',
    copyright:'© 2024 Food City. Все права защищены.',
    som:'сом', dona_word:'штук',
  }
};

// ── Joriy til ────────────────────────────────────────────────
let LANG = localStorage.getItem('fc_lang') || 'ky';

function t(key) {
  return (UI[LANG] || UI.ky)[key] || key;
}

// ── 1. Statik [data-t] matnlari ──────────────────────────────
function applyStaticTexts() {
  document.querySelectorAll('[data-t]').forEach(el => {
    const v = t(el.dataset.t);
    if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') el.placeholder = v;
    else el.textContent = v;
  });
  document.documentElement.lang = LANG === 'ru' ? 'ru' : LANG === 'uz' ? 'uz' : 'ky';
}

// ── 2. Kategoriyalar (HOME sahifa) ───────────────────────────
function applyCategoriesHome() {
  const cats = window.FC_CATS || [];
  cats.forEach((cat, i) => {
    const nameEl  = document.getElementById('cat-name-'  + i);
    const countEl = document.getElementById('cat-count-' + i);
    if (nameEl)  nameEl.textContent  = cat[LANG] || cat.ky || cat.name || '—';
    if (countEl) countEl.textContent = (countEl.dataset.count || '0') + ' ' + t('dishes');
  });
}

// ── 3. Popular taomlar (HOME sahifa) ─────────────────────────
function applyPopularHome() {
  const pops = window.FC_POPULAR || [];
  pops.forEach((item, i) => {
    const nameEl = document.getElementById('pop-name-' + i);
    const descEl = document.getElementById('pop-desc-' + i);
    if (nameEl) nameEl.textContent = item[LANG] || item.ky || '—';
    if (descEl) {
      const desc = item['desc_' + LANG] || item.desc_ky || '';
      descEl.textContent = desc.length > 80 ? desc.slice(0, 80) + '…' : desc;
    }
  });
}

// ── 4. Kategoriya detail sahifasi ────────────────────────────
function applyCategoryDetail() {
  const cat     = window.FC_CAT      || null;
  const allCats = window.FC_ALL_CATS || [];
  const items   = window.FC_ITEMS    || [];

  // Page hero
  if (cat) {
    const titleEl   = document.getElementById('pageCatTitle');
    const nameEl    = document.getElementById('pageCatName');
    const descEl    = document.getElementById('pageCatDesc');
    const catName   = cat[LANG] || cat.ky || '—';
    if (titleEl) titleEl.textContent = catName;
    if (nameEl)  nameEl.textContent  = cat.icon + ' ' + catName;
    if (descEl)  descEl.textContent  = cat['desc_' + LANG] || cat.desc_ky || '';
  }

  // Sticky nav — har bir kategoriya nomi
  allCats.forEach((c, i) => {
    // nav-cat-N ichidagi span
    const navEl = document.querySelector('.nav-cat-name-' + i);
    if (navEl) navEl.textContent = c[LANG] || c.ky || '—';
  });

  // Menu items
  items.forEach((item, i) => {
    const nameEl = document.getElementById('item-name-' + i);
    const descEl = document.getElementById('item-desc-' + i);
    if (nameEl) nameEl.textContent = item[LANG] || item.ky || '—';
    if (descEl) descEl.textContent = item['desc_' + LANG] || item.desc_ky || '';
  });

  // "дона" so'zini barcha narx qatorlarida yangilash
  document.querySelectorAll('[data-dona]').forEach(el => {
    const count = el.dataset.dona;
    el.innerHTML = count + ' <span class="dona-word">' + t('dona_word') + '</span>';
  });

  // "X тамак табылды"
  const foundEl = document.getElementById('itemsFoundText');
  if (foundEl) foundEl.textContent = (foundEl.dataset.count || '0') + ' ' + t('dishes_found');

  // Other categories pills
  allCats.forEach((c, i) => {
    const nameEl = document.querySelector('.other-cat-name-' + i);
    if (nameEl) nameEl.textContent = c[LANG] || c.ky || '—';
  });
}

// ── Master: hammani bir vaqtda qo'llaymiz ────────────────────
function applyAll() {
  applyStaticTexts();
  if (window.FC_CATS)    applyCategoriesHome();
  if (window.FC_POPULAR) applyPopularHome();
  if (window.FC_ITEMS !== undefined) applyCategoryDetail();
}

// ── Til o'zgartirish ─────────────────────────────────────────
function setLang(lang) {
  LANG = lang;
  localStorage.setItem('fc_lang', lang);
  applyAll();
  syncLangUI();
}

// ── Lang UI (buttons) ────────────────────────────────────────
function syncLangUI() {
  document.querySelectorAll('.lang-opt').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.lang === LANG);
  });
  const cur = document.getElementById('langCurrent');
  if (cur) cur.textContent = { ky:'КЫ', uz:'ЎЗ', ru:'РУ' }[LANG] || 'КЫ';
  // mobile buttons
  document.querySelectorAll('.mob-lang-btn').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.lang === LANG);
  });
}

// ── DOM tayyor bo'lganda ishga tushamiz ──────────────────────
document.addEventListener('DOMContentLoaded', () => {
  applyAll();
  syncLangUI();

  // barcha lang tugmalariga listener
  document.querySelectorAll('.lang-opt').forEach(btn => {
    btn.addEventListener('click', () => setLang(btn.dataset.lang));
  });
});
