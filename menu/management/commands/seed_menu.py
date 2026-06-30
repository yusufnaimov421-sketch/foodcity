"""
python manage.py seed_menu
3 tilda demo ma'lumotlar
"""
from django.core.management.base import BaseCommand
from menu.models import Category, MenuItem

DEMO = [
    {
        'name': 'shaurma', 'icon': '🥙', 'order': 1,
        'name_ky': 'Шаурма', 'name_uz': 'Шаурма', 'name_ru': 'Шаурма',
        'description_ky': 'Чыгыштын эң белгилүү тамагы — жаңы ингредиенттер менен',
        'description_uz': 'Шарқнинг энг машҳур кўча тaomlari — янги ингредиентлар билан',
        'description_ru': 'Самое популярное блюдо Востока — со свежими ингредиентами',
        'items': [
            {
                'name': 'Klassik Shaurma',
                'name_ky': 'Классик Шаурма', 'name_uz': 'Классик Шаурма', 'name_ru': 'Классическая Шаурма',
                'description_ky': 'Уй малынын эти, таза жашылчалар, атайын соус',
                'description_uz': 'Мол гўшти, тоза сабзавотлар, махсус соус',
                'description_ru': 'Говядина, свежие овощи, фирменный соус',
                'price': 150, 'weight': '350г', 'is_popular': True,
            },
            {
                'name': 'Tovuqli Shaurma',
                'name_ky': 'Тооктун Шаурмасы', 'name_uz': 'Товуқли Шаурма', 'name_ru': 'Шаурма с курицей',
                'description_ky': 'Грильде бышырылган тоок, кыяр, помидор',
                'description_uz': 'Grillда пишириlган товуқ, бодринг, помидор',
                'description_ru': 'Куриное филе гриль, огурец, помидор',
                'price': 130, 'weight': '320г', 'is_popular': True,
            },
            {
                'name': 'Double Shaurma',
                'name_ky': 'Кош Шаурма', 'name_uz': 'Qoʻsh Shaurma', 'name_ru': 'Двойная Шаурма',
                'description_ky': 'Эки хил эт — уй малы жана тоок, чоң порция',
                'description_uz': 'Икки хил гўшт — мол ва товуқ, катта порция',
                'description_ru': 'Два вида мяса — говядина и курица, большая порция',
                'price': 200, 'weight': '500г', 'is_new': True,
            },
            {
                'name': 'Veggie Shaurma',
                'name_ky': 'Жашылча Шаурма', 'name_uz': 'Sabzavotli Shaurma', 'name_ru': 'Вегетарианская Шаурма',
                'description_ky': 'Этсиз — бышырылган жашылчалар жана фета',
                'description_uz': 'Гўштсиз — пиширилган сабзавотлар ва фета пишлоқ',
                'description_ru': 'Без мяса — запечённые овощи и сыр фета',
                'price': 110, 'weight': '300г', 'is_new': True,
            },
        ]
    },
    {
        'name': 'sushi', 'icon': '🍣', 'order': 2,
        'name_ky': 'Суши', 'name_uz': 'Суши', 'name_ru': 'Суши',
        'description_ky': 'Жапон ашканасынын эң мыкты тамактары — жаңы балык менен',
        'description_uz': 'Яpon ошхонасининг энг сара таomлари — янги балиқ билан',
        'description_ru': 'Лучшие блюда японской кухни — со свежей рыбой',
        'items': [
            {
                'name': 'Losos Roll',
                'name_ky': 'Лосось Ролл (8 дана)', 'name_uz': 'Лосос Ролл (8 дона)', 'name_ru': 'Лосось Ролл (8 шт)',
                'description_ky': 'Жаңы лосось, авокадо, крем пишик',
                'description_uz': 'Янги лосос, авокадо, крем пишлоқ',
                'description_ru': 'Свежий лосось, авокадо, сливочный сыр',
                'price': 280, 'weight': '280г', 'is_popular': True,
            },
            {
                'name': 'Philadelphia Roll',
                'name_ky': 'Филадельфия Ролл', 'name_uz': 'Filadelfia Roll', 'name_ru': 'Ролл Филадельфия',
                'description_ky': 'Лосось, Филадельфия пишик, кыяр',
                'description_uz': 'Лосос, Филадельфия пишлоқ, бодринг',
                'description_ru': 'Лосось, сыр Филадельфия, огурец',
                'price': 320, 'weight': '300г', 'is_popular': True,
            },
            {
                'name': 'Dragon Roll',
                'name_ky': 'Дракон Ролл', 'name_uz': 'Drakon Roll', 'name_ru': 'Ролл Дракон',
                'description_ky': 'Каридес, авокадо, унаги соус',
                'description_uz': 'Qarides, avokado, unagi sous',
                'description_ru': 'Креветки, авокадо, соус унаги',
                'price': 350, 'weight': '320г', 'is_new': True,
            },
            {
                'name': 'California Roll',
                'name_ky': 'Калифорния Ролл (8 дана)', 'name_uz': 'Kaliforniya Roll (8 dona)', 'name_ru': 'Ролл Калифорния (8 шт)',
                'description_ky': 'Краб, авокадо, кыяр, тобико',
                'description_uz': 'Krab, avokado, bodring, tobiko',
                'description_ru': 'Краб, авокадо, огурец, тобико',
                'price': 260, 'weight': '260г',
            },
        ]
    },
    {
        'name': 'ichimliklar', 'icon': '🥤', 'order': 3,
        'name_ky': 'Суусундуктар', 'name_uz': 'Ичимликлар', 'name_ru': 'Напитки',
        'description_ky': 'Муздак жана ысык суусундуктар — свежевыжатыйдан кофеге чейин',
        'description_uz': 'Sovuq va issiq ichimliklar — yangi meva sharbatlaridan tortib klassik qahvagacha',
        'description_ru': 'Холодные и горячие напитки — от свежевыжатого до кофе',
        'items': [
            {
                'name': 'Apelsin Sharbati',
                'name_ky': 'Апельсин Шарбаты', 'name_uz': 'Апелсин Шарбати', 'name_ru': 'Апельсиновый сок',
                'description_ky': 'Жаңы сыгылган апельсин',
                'description_uz': 'Янги сиқилган апелсин',
                'description_ru': 'Свежевыжатый апельсин',
                'price': 90, 'weight': '400мл', 'is_popular': True,
            },
            {
                'name': 'Mango Smoothie',
                'name_ky': 'Манго Смузи', 'name_uz': 'Манго Смузи', 'name_ru': 'Манго Смузи',
                'description_ky': 'Жаңы манго, йогурт, бал',
                'description_uz': 'Янги манго, yogurt, asal',
                'description_ru': 'Свежее манго, йогурт, мёд',
                'price': 110, 'weight': '400мл', 'is_popular': True,
            },
            {
                'name': 'Limoniya',
                'name_ky': 'Лимонад', 'name_uz': 'Limoniya', 'name_ru': 'Лимонад',
                'description_ky': 'Жаңы лимон, жалбыз, газдалган суу',
                'description_uz': 'Yangi limon, yalpiz, gazlangan suv',
                'description_ru': 'Свежий лимон, мята, газированная вода',
                'price': 80, 'weight': '500мл',
            },
            {
                'name': 'Kapuchino',
                'name_ky': 'Капучино', 'name_uz': 'Kapuchino', 'name_ru': 'Капучино',
                'description_ky': 'Эспрессо, буулатылган сүт, көбүк',
                'description_uz': 'Espresso, buglatilgan sut, ko\'pik',
                'description_ru': 'Эспрессо, вспененное молоко, пена',
                'price': 90, 'weight': '300мл', 'is_popular': True,
            },
            {
                'name': 'Qora Choy',
                'name_ky': 'Кара Чай', 'name_uz': 'Qora Choy', 'name_ru': 'Чёрный чай',
                'description_ky': 'Цейлон кара чай, кант жана лимон менен',
                'description_uz': 'Ceylon qora choy, shakar va limon bilan',
                'description_ru': 'Цейлонский чёрный чай, с сахаром и лимоном',
                'price': 50, 'weight': '400мл',
            },
        ]
    },
    {
        'name': 'fast-food', 'icon': '🍔', 'order': 4,
        'name_ky': 'Фаст Фуд', 'name_uz': 'Fast Food', 'name_ru': 'Фаст Фуд',
        'description_ky': 'Тез жана даамдуу — классик бургерлер, фри жана башкалар',
        'description_uz': 'Tez va mazali — klassik burgerlar, fri va boshqalar',
        'description_ru': 'Быстро и вкусно — классические бургеры, фри и другое',
        'items': [
            {
                'name': 'Klassik Burger',
                'name_ky': 'Классик Бургер', 'name_uz': 'Klassik Burger', 'name_ru': 'Классический Бургер',
                'description_ky': 'Уй малынын котлети, помидор, кыяр, соус',
                'description_uz': 'Mol go\'shti cutlet, pomidor, bodring, sous',
                'description_ru': 'Говяжья котлета, помидор, огурец, соус',
                'price': 180, 'weight': '380г', 'is_popular': True,
            },
            {
                'name': 'Double Cheese Burger',
                'name_ky': 'Кош Чиз Бургер', 'name_uz': 'Double Cheese Burger', 'name_ru': 'Двойной Чизбургер',
                'description_ky': 'Эки котлет, эки чеддар, бекон',
                'description_uz': 'Ikki cutlet, ikki cheddar, bekon',
                'description_ru': 'Две котлеты, двойной чеддер, бекон',
                'price': 230, 'weight': '450г', 'is_popular': True, 'is_new': True,
            },
            {
                'name': 'Fri Kartoshka',
                'name_ky': 'Картошка Фри (L)', 'name_uz': 'Fri Kartoshka (L)', 'name_ru': 'Картофель Фри (L)',
                'description_ky': 'Алтын кубуруп бышырылган, туздалган',
                'description_uz': 'Oltin qovurilgan, tuzlangan',
                'description_ru': 'Золотистый, хрустящий, с солью',
                'price': 80, 'weight': '250г',
            },
            {
                'name': 'Chicken Nuggets',
                'name_ky': 'Chicken Nuggets (10 дана)', 'name_uz': 'Chicken Nuggets (10 dona)', 'name_ru': 'Куриные Наггетсы (10 шт)',
                'description_ky': 'Хрустящий наггетс, соус менен',
                'description_uz': 'Crispy nuggets, sous bilan',
                'description_ru': 'Хрустящие наггетсы, с соусом',
                'price': 130, 'weight': '200г',
            },
        ]
    },
    {
        'name': 'desertlar', 'icon': '🍰', 'order': 5,
        'name_ky': 'Десерттер', 'name_uz': 'Desertlar', 'name_ru': 'Десерты',
        'description_ky': 'Таттуулуктардын дүйнөсү — торт, пирожное жана башка даамдуу десерттер',
        'description_uz': 'Shirinliklarning olami — tort, pirozhnoye va boshqa mazali desertlar',
        'description_ru': 'Мир сладкого — торты, пирожные и другие десерты',
        'items': [
            {
                'name': 'Tiramisu',
                'name_ky': 'Тирамису', 'name_uz': 'Tiramisu', 'name_ru': 'Тирамису',
                'description_ky': 'Классикалык итальян десерти, маскарпоне, кофе',
                'description_uz': 'Klassik italyan deserti, mascarpone, qahva',
                'description_ru': 'Классический итальянский десерт, маскарпоне, кофе',
                'price': 180, 'weight': '180г', 'is_popular': True,
            },
            {
                'name': 'Shokoladli Fondant',
                'name_ky': 'Шоколад Фондан', 'name_uz': 'Shokoladli Fondant', 'name_ru': 'Шоколадный Фондан',
                'description_ky': 'Ысык шоколад ичинде суюк, муздак мороженое менен',
                'description_uz': 'Issiq shokolad ichida suyuq, muzqaymoq bilan',
                'description_ru': 'Горячий шоколад внутри, с мороженым',
                'price': 160, 'weight': '150г', 'is_popular': True, 'is_new': True,
            },
            {
                'name': 'Cheesecake',
                'name_ky': 'Чизкейк', 'name_uz': 'Cheesecake', 'name_ru': 'Чизкейк',
                'description_ky': 'Филадельфия чизкейк, жер жемиш мусс менен',
                'description_uz': 'Philadelphia cheesecake, yerto\'la mousse',
                'description_ru': 'Чизкейк с Филадельфией, клубничный мусс',
                'price': 170, 'weight': '160г',
            },
            {
                'name': 'Baklava',
                'name_ky': 'Баклава', 'name_uz': 'Baklava', 'name_ru': 'Пахлава',
                'description_ky': '6 дана улуттук баклава, балдуу',
                'description_uz': '6 dona milliy baklava, asalli',
                'description_ru': '6 штук национальной пахлавы, с мёдом',
                'price': 130, 'weight': '200г', 'is_popular': True,
            },
        ]
    },
]


class Command(BaseCommand):
    help = '3 tilda demo menyu ma\'lumotlarini yuklaydi'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.MIGRATE_HEADING('\n🍽️  Food City — Demo data yuklanmoqda...\n'))
        cats, items = 0, 0

        for d in DEMO:
            item_data = d.pop('items', [])
            cat, created = Category.objects.get_or_create(
                name=d['name'], defaults=d
            )
            if created:
                cats += 1
                self.stdout.write(f'  ✅ Kategoriya: {cat}')
            else:
                self.stdout.write(f'  ⏭️  Mavjud: {cat}')

            for i in item_data:
                obj, ic = MenuItem.objects.get_or_create(
                    name=i['name'], category=cat,
                    defaults={
                        'price': i.get('price', 0),
                        'weight': i.get('weight', ''),
                        'name_ky': i.get('name_ky', ''),
                        'name_uz': i.get('name_uz', ''),
                        'name_ru': i.get('name_ru', ''),
                        'description_ky': i.get('description_ky', ''),
                        'description_uz': i.get('description_uz', ''),
                        'description_ru': i.get('description_ru', ''),
                        'is_popular': i.get('is_popular', False),
                        'is_new':     i.get('is_new', False),
                        'is_available': True,
                    }
                )
                if ic: items += 1

        self.stdout.write(self.style.SUCCESS(
            f'\n✨ Tayyor! {cats} ta kategoriya, {items} ta taom qo\'shildi.\n'
            f'   Admin: http://127.0.0.1:8000/admin/\n'
            f'   Sayt:  http://127.0.0.1:8000/\n'
        ))
