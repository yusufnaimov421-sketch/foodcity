"""
Istanbul Cafe - Main URL Configuration
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Custom admin site header
admin.site.site_header = "Food City — Бошқарув Панели"
admin.site.site_title  = "Food City Админ"
admin.site.index_title = "Хуш келибсиз!"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('menu.urls')),
    path('qr/', include('qrcode_generator.urls')),
]

# Media fayllarni har doim serve qilish (DEBUG=True/False bo'lishidan qat'iy nazar)
# Kichik/o'rta loyihalar uchun bu xavfsiz - rasmlar to'g'ri ko'rinishi muhimroq
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Static fayllar faqat DEBUG rejimida Django orqali (production'da WhiteNoise ishlatadi)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
