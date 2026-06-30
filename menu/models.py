"""
Menu App — Models
Food City — 3 tilli (ky, uz, ru) kategoriyalar va taomlar
"""
from django.db import models
from django.utils.text import slugify
import re


class Category(models.Model):
    ICON_CHOICES = [
        ('🍣', 'Суши / Роллы'),
        ('🍕', 'Пицца / Pizza'),
        ('🍜', 'WOK'),
        ('🎁', 'Сеты / Sets'),
        ('🍟', 'Снеки / Snacks'),
        ('🍔', 'Фаст Фуд / Fast Food'),
        ('🍦', 'Мороженое / Ice Cream'),
        ('🥫', 'Соусы / Sauces'),
        ('🥤', 'Милкшейки / Milkshakes'),
        ('🧋', 'Напитки / Drinks'),
        ('🍵', 'Чаи / Tea'),
        ('🥙', 'Шаурма / Shawarma'),
        ('🍰', 'Десертлар / Desserts'),
        ('🥗', 'Салатлар / Salads'),
        ('🍗', 'Товуқ таомлар / Chicken'),
        ('🍱', 'Бошқа / Other'),
    ]

    # Asosiy (slug uchun ishlatiladigan) nom
    name        = models.CharField(max_length=100, verbose_name="Номи (URL учун, лотинча)")
    slug        = models.SlugField(max_length=120, unique=True, blank=True, verbose_name="Slug (URL)")
    icon        = models.CharField(max_length=10, choices=ICON_CHOICES, default='🍱', verbose_name="Эмодзи икон (расм бўлмаса)")
    image       = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="Расм (категория учун фото)")

    # 3 tilda nom
    name_ky     = models.CharField(max_length=100, verbose_name="Аты (Кыргызча)", blank=True)
    name_uz     = models.CharField(max_length=100, verbose_name="Номи (Ўзбекча)", blank=True)
    name_ru     = models.CharField(max_length=100, verbose_name="Название (Русский)", blank=True)

    # 3 tilda tavsif
    description_ky = models.TextField(blank=True, verbose_name="Сүрөттөмө (Кыргызча)")
    description_uz = models.TextField(blank=True, verbose_name="Тавсиф (Ўзбекча)")
    description_ru = models.TextField(blank=True, verbose_name="Описание (Русский)")

    order       = models.PositiveIntegerField(default=0, verbose_name="Тартиб рақами")
    is_active   = models.BooleanField(default=True, verbose_name="Фаолми?")
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = "Категория"
        verbose_name_plural = "Категориялар"
        ordering            = ['order', 'name']

    def __str__(self):
        return f"{self.icon} {self.name}"

    def get_name(self, lang='ky'):
        """Berilgan tilda nom qaytaradi, bo'lmasa asosiy nomni"""
        val = getattr(self, f'name_{lang}', '') or ''
        return val.strip() if val.strip() else self.name

    def get_description(self, lang='ky'):
        val = getattr(self, f'description_{lang}', '') or ''
        return val.strip() if val.strip() else ''

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name)
            if not base:
                base = re.sub(r'[^\w\s-]', '', self.name.lower())
                base = re.sub(r'[\s_-]+', '-', base).strip('-')
            if not base:
                base = f"category-{Category.objects.count() + 1}"
            self.slug = base
        super().save(*args, **kwargs)

    def get_active_items(self):
        return self.items.filter(is_available=True)


class MenuItem(models.Model):
    category    = models.ForeignKey(Category, on_delete=models.CASCADE,
                                    related_name='items', verbose_name="Категория")

    # Asosiy nom
    name        = models.CharField(max_length=200, verbose_name="Таом номи (асосий)")

    # 3 tilda nom
    name_ky     = models.CharField(max_length=200, blank=True, verbose_name="Аты (Кыргызча)")
    name_uz     = models.CharField(max_length=200, blank=True, verbose_name="Номи (Ўзбекча)")
    name_ru     = models.CharField(max_length=200, blank=True, verbose_name="Название (Русский)")

    # 3 tilda tavsif
    description_ky = models.TextField(blank=True, verbose_name="Сүрөттөмө (Кыргызча)")
    description_uz = models.TextField(blank=True, verbose_name="Тавсиф (Ўзбекча)")
    description_ru = models.TextField(blank=True, verbose_name="Описание (Русский)")

    price       = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Нархи (сом)")
    weight      = models.CharField(max_length=50, blank=True, verbose_name="Ҳажми (1-вариант, мас: 0.5л ёки 10)")

    price_2     = models.DecimalField(max_digits=10, decimal_places=0, blank=True, null=True,
                                       verbose_name="Иккинчи нархи (бўлса)")
    weight_2    = models.CharField(max_length=50, blank=True, verbose_name="Ҳажми (2-вариант)")

    price_3     = models.DecimalField(max_digits=10, decimal_places=0, blank=True, null=True,
                                       verbose_name="Учинчи нархи (бўлса)")
    weight_3    = models.CharField(max_length=50, blank=True, verbose_name="Ҳажми (3-вариант)")

    # Agar weight shunchaki dona/штук sonini bildirsa (масалан "10"),
    # so'z (дона/штук) 3 tilda avtomatik qo'shiladi front-endda.
    weight_unit = models.CharField(
        max_length=20, blank=True,
        choices=[
            ('',     'Йўқ (масалан: 0.5л, 34см каби тайёр матн)'),
            ('dona', 'Дона (штук) — сон киритилади, сўз 3 тилда автоматик'),
        ],
        default='',
        verbose_name="Ҳажм тури"
    )

    image       = models.ImageField(upload_to='menu_items/%Y/%m/', blank=True, null=True, verbose_name="Расм")
    is_available= models.BooleanField(default=True,  verbose_name="Мавжудми?")
    is_popular  = models.BooleanField(default=False, verbose_name="Машҳурми? (Тавсия)")
    is_new      = models.BooleanField(default=False, verbose_name="Янгими?")
    order       = models.PositiveIntegerField(default=0, verbose_name="Тартиб рақами")
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = "Менью элементи"
        verbose_name_plural = "Менью элементлари"
        ordering            = ['order', 'name']

    def __str__(self):
        return f"{self.name} — {int(self.price):,} сом"

    def get_name(self, lang='ky'):
        val = getattr(self, f'name_{lang}', '') or ''
        return val.strip() if val.strip() else self.name

    def get_description(self, lang='ky'):
        val = getattr(self, f'description_{lang}', '') or ''
        return val.strip() if val.strip() else ''

    def formatted_price(self):
        return f"{int(self.price):,}".replace(',', ' ')

    def formatted_price_2(self):
        if self.price_2 is not None:
            return f"{int(self.price_2):,}".replace(',', ' ')
        return ''

    def has_second_price(self):
        return self.price_2 is not None and self.weight_2

    def formatted_price_3(self):
        if self.price_3 is not None:
            return f"{int(self.price_3):,}".replace(',', ' ')
        return ''

    def has_third_price(self):
        return self.price_3 is not None and self.weight_3