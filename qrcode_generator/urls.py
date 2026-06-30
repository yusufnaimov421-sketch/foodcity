from django.urls import path
from . import views

app_name = 'qrcode_generator'

urlpatterns = [
    path('', views.generate_qr_page, name='qr_page'),
    path('download/', views.download_qr_png, name='download_qr'),
    path('svg/', views.qr_svg, name='qr_svg'),
]
