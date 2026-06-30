"""
Menu App — Admin (Ўзбекча Кирилл)
3 tilli maydonlar bilan
"""
from django.contrib import admin
from django.utils.html import format_html
from .models import Category, MenuItem


class MenuItemInline(admin.TabularInline):
    model  = MenuItem
    extra  = 1
    fields = (
        'name', 'price', 'weight',
        'is_available', 'is_popular', 'is_new', 'order',
        'image_preview',
    )
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:52px;height:52px;object-fit:cover;border-radius:8px;"/>',
                obj.image.url
            )
        return "—"
    image_preview.short_description = "Расм"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display  = ('icon_name', 'name_ky', 'name_uz', 'name_ru', 'items_count', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter   = ('is_active',)
    search_fields = ('name', 'name_ky', 'name_uz', 'name_ru')
    prepopulated_fields = {'slug': ('name',)}
    inlines       = [MenuItemInline]
    ordering      = ('order', 'name')

    fieldsets = (
        ("🔗 Асосий маълумот (URL учун)", {
            'fields': ('name', 'slug', 'icon', 'image', 'order', 'is_active'),
        }),
        ("🇰🇬 Кыргызча", {
            'fields': ('name_ky', 'description_ky'),
            'classes': ('collapse',),
        }),
        ("🇺🇿 Ўзбекча", {
            'fields': ('name_uz', 'description_uz'),
            'classes': ('collapse',),
        }),
        ("🇷🇺 Русский", {
            'fields': ('name_ru', 'description_ru'),
            'classes': ('collapse',),
        }),
    )

    def icon_name(self, obj):
        return format_html('<span style="font-size:1.4em">{}</span> <strong>{}</strong>', obj.icon, obj.name)
    icon_name.short_description = "Категория"

    def items_count(self, obj):
        active = obj.items.filter(is_available=True).count()
        total  = obj.items.count()
        color  = '#27ae60' if active > 0 else '#e74c3c'
        return format_html('<span style="color:{};font-weight:bold">{}/{}</span>', color, active, total)
    items_count.short_description = "Мавжуд/Жами"


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display  = ('image_thumb', 'name', 'name_ky', 'name_uz', 'name_ru',
                     'category', 'price_display', 'weight', 'is_available', 'is_popular', 'is_new', 'order')
    list_editable = ('is_available', 'is_popular', 'is_new', 'order')
    list_filter   = ('category', 'is_available', 'is_popular', 'is_new')
    search_fields = ('name', 'name_ky', 'name_uz', 'name_ru', 'category__name')
    ordering      = ('category', 'order', 'name')
    list_per_page = 25

    fieldsets = (
        ("🍽️ Асосий", {
            'fields': ('category', 'name', 'image', 'is_available', 'is_popular', 'is_new', 'order'),
        }),
        ("💰 Нарх ва ҳажм", {
            'fields': ('price', 'weight', 'weight_unit', 'price_2', 'weight_2', 'price_3', 'weight_3'),
            'description': "Агар маҳсулот 2 ёки 3 хил ҳажмда сотилса, иккинчи/учинчи нарх ва ҳажмни ҳам киритинг.",
        }),
        ("🇰🇬 Кыргызча", {
            'fields': ('name_ky', 'description_ky'),
            'classes': ('collapse',),
        }),
        ("🇺🇿 Ўзбекча", {
            'fields': ('name_uz', 'description_uz'),
            'classes': ('collapse',),
        }),
        ("🇷🇺 Русский", {
            'fields': ('name_ru', 'description_ru'),
            'classes': ('collapse',),
        }),
    )

    def image_thumb(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:48px;height:48px;object-fit:cover;border-radius:8px;"/>',
                obj.image.url
            )
        return format_html('<span style="font-size:1.4em">🍽️</span>')
    image_thumb.short_description = "Расм"

    def price_display(self, obj):
        return format_html(
            '<strong style="color:#c0392b">{} сом</strong>',
            f"{int(obj.price):,}".replace(',', ' ')
        )
    price_display.short_description = "Нархи"
    price_display.admin_order_field = 'price'
