"""
Menu App — Views
Barcha til ma'lumotlari JSON sifatida templatega uzatiladi
"""
import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Category, MenuItem


def _category_json(cat):
    return {
        'id':   cat.id,
        'slug': cat.slug,
        'icon': cat.icon,
        'ky':   cat.get_name('ky'),
        'uz':   cat.get_name('uz'),
        'ru':   cat.get_name('ru'),
        'desc_ky': cat.get_description('ky'),
        'desc_uz': cat.get_description('uz'),
        'desc_ru': cat.get_description('ru'),
        'count': cat.get_active_items().count(),
    }


def _item_json(item, request=None):
    return {
        'id':       item.id,
        'ky':       item.get_name('ky'),
        'uz':       item.get_name('uz'),
        'ru':       item.get_name('ru'),
        'desc_ky':  item.get_description('ky'),
        'desc_uz':  item.get_description('uz'),
        'desc_ru':  item.get_description('ru'),
        'price':    item.formatted_price(),
        'weight':   item.weight,
        'is_popular': item.is_popular,
        'is_new':   item.is_new,
        'image':    (request.build_absolute_uri(item.image.url)
                     if request and item.image else
                     item.image.url if item.image else ''),
    }


def home(request):
    categories   = Category.objects.filter(is_active=True).prefetch_related('items')
    popular_items = MenuItem.objects.filter(
        is_available=True, is_popular=True
    ).select_related('category')[:8]

    cats_json    = json.dumps([_category_json(c) for c in categories],    ensure_ascii=False)
    popular_json = json.dumps([_item_json(i, request) for i in popular_items], ensure_ascii=False)

    context = {
        'categories':    categories,
        'popular_items': popular_items,
        'cats_json':     cats_json,
        'popular_json':  popular_json,
    }
    return render(request, 'menu/home.html', context)


def category_detail(request, slug):
    category       = get_object_or_404(Category, slug=slug, is_active=True)
    all_categories = Category.objects.filter(is_active=True)
    items          = category.items.filter(is_available=True).order_by('order', 'name')

    cat_json    = json.dumps(_category_json(category), ensure_ascii=False)
    all_cats_json = json.dumps([_category_json(c) for c in all_categories], ensure_ascii=False)
    items_json  = json.dumps([_item_json(i, request) for i in items], ensure_ascii=False)

    context = {
        'category':       category,
        'all_categories': all_categories,
        'items':          items,
        'cat_json':       cat_json,
        'all_cats_json':  all_cats_json,
        'items_json':     items_json,
    }
    return render(request, 'menu/category_detail.html', context)


def menu_api(request):
    categories = Category.objects.filter(is_active=True).prefetch_related('items')
    data = []
    for cat in categories:
        items = []
        for item in cat.items.filter(is_available=True):
            items.append({**_item_json(item, request), 'price_raw': int(item.price)})
        data.append({**_category_json(cat), 'items': items})
    return JsonResponse({'categories': data}, json_dumps_params={'ensure_ascii': False})
