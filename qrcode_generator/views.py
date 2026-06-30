"""
QR Code Generator - Views
Sayt uchun QR kod generatsiya qilish
"""
import io
import qrcode
from qrcode.image.svg import SvgImage
from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings


def generate_qr_page(request):
    """QR kod sahifasi — ko'rish va yuklab olish"""
    site_url = request.build_absolute_uri('/')
    context = {
        'site_url': site_url,
    }
    return render(request, 'qrcode/qr_page.html', context)


def download_qr_png(request):
    """PNG formatida QR kod yuklab olish"""
    url = request.build_absolute_uri('/')
    custom_url = request.GET.get('url', url)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=4,
    )
    qr.add_data(custom_url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="#1a0a00", back_color="#fff8f0")

    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)

    response = HttpResponse(buffer, content_type='image/png')
    response['Content-Disposition'] = 'attachment; filename="istanbul-cafe-qr.png"'
    return response


def qr_svg(request):
    """SVG formatida QR kod (inline uchun)"""
    url = request.build_absolute_uri('/')
    custom_url = request.GET.get('url', url)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        image_factory=SvgImage,
    )
    qr.add_data(custom_url)
    qr.make(fit=True)

    img = qr.make_image()
    buffer = io.BytesIO()
    img.save(buffer)
    svg_data = buffer.getvalue().decode('utf-8')

    return HttpResponse(svg_data, content_type='image/svg+xml')
