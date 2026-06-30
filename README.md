# ☕ Istanbul Cafe — Raqamli Menyu Tizimi

Django + HTML/CSS/JS asosida qurilgan professional restoran menyu tizimi.
QR kod orqali kirish, kategoriyalar, taomlar — hamma narsa admin panel orqali boshqariladi.

---

## 📁 Loyiha Tuzilmasi

```
istanbul_cafe/
├── manage.py
├── requirements.txt
├── db.sqlite3                    ← auto yaratiladi
│
├── istanbul_cafe/                ← asosiy config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── menu/                         ← asosiy app
│   ├── models.py                 ← Category, MenuItem
│   ├── views.py                  ← home, category_detail, menu_api
│   ├── admin.py                  ← custom admin panel
│   ├── urls.py
│   ├── apps.py
│   └── management/
│       └── commands/
│           └── seed_menu.py      ← demo data loader
│
├── qrcode_generator/             ← QR kod app
│   ├── views.py
│   ├── urls.py
│   └── apps.py
│
├── templates/
│   ├── base.html
│   ├── menu/
│   │   ├── home.html
│   │   └── category_detail.html
│   └── qrcode/
│       └── qr_page.html
│
├── static/
│   ├── css/main.css              ← barcha stillar
│   └── js/main.js               ← barcha JS
│
└── media/                        ← yuklangan rasmlar
```

---

## 🚀 Ishga Tushirish (Step-by-Step)

### 1. Virtual muhit yaratish

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python -m venv venv
source venv/bin/activate
```

### 2. Kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

### 3. Ma'lumotlar bazasini sozlash

```bash
python manage.py makemigrations menu
python manage.py makemigrations
python manage.py migrate
```

### 4. Admin foydalanuvchi yaratish

```bash
python manage.py createsuperuser
# Username, email, password kiriting
```

### 5. (Ixtiyoriy) Demo ma'lumotlarni yuklash

```bash
python manage.py seed_menu
# 5 ta kategoriya va 30+ ta taom avtomatik qo'shiladi
```

### 6. Serverni ishga tushirish

```bash
python manage.py runserver
```

---

## 🔗 URL Manzillar

| URL | Tavsif |
|-----|--------|
| `http://localhost:8000/` | Asosiy sahifa (kategoriyalar, mashhur taomlar) |
| `http://localhost:8000/category/<slug>/` | Kategoriya sahifasi |
| `http://localhost:8000/admin/` | Admin panel |
| `http://localhost:8000/qr/` | QR kod sahifasi |
| `http://localhost:8000/qr/download/` | QR kodni PNG yuklab olish |
| `http://localhost:8000/qr/svg/` | QR SVG (inline) |
| `http://localhost:8000/api/menu/` | JSON API |

---

## 🎛️ Admin Panel Imkoniyatlari

- **Kategoriyalar**: qo'shish, o'chirish, tartib, emoji ikon, slug
- **Taomlar**: rasm yuklash, narx, og'irlik, mashhur/yangi belgilash
- **Inline editing**: Kategoriya ichida taomlarni to'g'ridan boshqarish
- **Image preview**: admin ro'yxatida kichik rasm ko'rinishi
- **Filter & Search**: kategoriya, mavjudlik, mashhur bo'yicha

---

## 🖨️ QR Kod Foydalanish

1. `http://localhost:8000/qr/` sahifasiga kiring
2. PNG yuklab oling yoki chop eting
3. Har bir stol ustiga joylashtiring
4. Mehmonlar skanerlaydi → menyu telefonida ochiladi
5. Ofitsiant kelib og'zaki buyurtma oladi

---

## ⚙️ PostgreSQL ga O'tkazish (ixtiyoriy)

`settings.py` da:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'istanbul_cafe_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

```bash
pip install psycopg2-binary
python manage.py migrate
```

---

## 🔐 Production Deploy

```python
# settings.py
DEBUG = False
SECRET_KEY = 'yangi-yashirin-kalit'
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
```

```bash
python manage.py collectstatic
```

---

## 📱 Texnologiyalar

- **Backend**: Django 4.2 (Python)
- **Database**: SQLite (default) / PostgreSQL
- **Frontend**: Vanilla HTML5, CSS3, JavaScript (ES6+)
- **Fonts**: Playfair Display + DM Sans (Google Fonts)
- **QR**: `qrcode` Python kutubxonasi
- **Images**: Pillow (rasm yuklash va qayta ishlash)

---

*Istanbul Cafe Digital Menu — Senior Fullstack Project*
