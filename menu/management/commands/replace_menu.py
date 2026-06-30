"""
python manage.py replace_menu

Eski barcha kategoriya va taomlarni o'chirib,
yangi (Food City Vue loyihasidan olingan) ma'lumotlarni
3 tilda (ky/uz/ru) qo'shadi.
"""
from django.core.management.base import BaseCommand
from django.core.files import File
from menu.models import Category, MenuItem
import os

MEDIA_DIR = os.path.join('media', 'menu_items', 'seed')
CAT_IMG_DIR = os.path.join('media', 'categories')


def img(filename):
    """seed papkasidagi rasm yo'lini qaytaradi (mavjud bo'lsa)"""
    path = os.path.join(MEDIA_DIR, filename)
    return path if os.path.exists(path) else None


def cat_img(filename):
    """categories papkasidagi rasm yo'lini qaytaradi (mavjud bo'lsa)"""
    path = os.path.join(CAT_IMG_DIR, filename)
    return path if os.path.exists(path) else None


# Har kategoriya slug -> cover rasm fayl nomi
CATEGORY_IMAGES = {
    'rolls':      'rolls.jpg',
    'pizza':      'pizza.jpg',
    'wok':        'wok.jpg',
    'sets':       'sets.jpg',
    'snacks':     'snacks.jpg',
    'fastfood':   'fastfood.jpg',
    'icecream':   'icecream.jpg',
    'sauces':     'sauces.jpg',
    'milkshakes': 'milkshakes.jpg',
    'drinks':     'drinks.jpg',
    'tea':        'tea.jpg',
}


# ============================================================
#  KATEGORIYALAR VA TAOMLAR — 3 TILDA
# ============================================================
DATA = [

    # ───────────────────────── РОЛЛЫ ─────────────────────────
    {
        'name': 'rolls', 'icon': '🍣', 'order': 1,
        'name_ky': 'Роллдор', 'name_uz': 'Роллар', 'name_ru': 'Роллы',
        'description_ky': 'Жапон ашканасынын эң мыкты тамактары — жаңы балык менен',
        'description_uz': 'Япон ошхонасининг энг сара таомлари — янги балиқ билан',
        'description_ru': 'Лучшие блюда японской кухни — со свежей рыбой',
        'items': [
            {'name':'fila','price':350,'image':'roll_fila.jpg',
             'name_ky':'Филадельфия','name_uz':'Филадельфия','name_ru':'Филадельфия',
             'description_ky':'Лосось, крем пишик жана жаңы кыяр менен жумшак ролл. Япон ашканасынын классикасы.',
             'description_uz':'Лосос, крем пишлоқ ва янги бодринг билан юмшоқ ролл. Япон ошхонасининг классикаси.',
             'description_ru':'Нежный ролл с лососем, сливочным сыром и свежим огурцом. Классика японской кухни.'},
            {'name':'fila_ugor','price':380,'image':'roll_fila_ugor.jpg',
             'name_ky':'Фила угорь','name_uz':'Фила угорь','name_ru':'Фила угорь',
             'description_ky':'Ыстыкталган угорь, крем пишик жана кыяр, унаги соусу менен.',
             'description_uz':'Дамланган угорь, крем пишлоқ ва бодринг, унаги соуси билан.',
             'description_ru':'Сытный ролл с копчёным угрём, сливочным сыром и огурцом, с соусом унаги.'},
            {'name':'fila_miks','price':380,'image':'roll_fila_miks.jpg',
             'name_ky':'Фила микс','name_uz':'Фила микс','name_ru':'Фила микс',
             'description_ky':'Лосось жана угорьдун идеал айкалышы, крем пишик жана кыяр менен.',
             'description_uz':'Лосос ва угорнинг идеал уйғунлиги, крем пишлоқ ва бодринг билан.',
             'description_ru':'Идеальное сочетание лосося и угря со сливочным сыром и огурцом.'},
            {'name':'kalifornia','price':350,'image':'roll_kalifornia.jpg',
             'name_ky':'Калифорния','name_uz':'Калифорния','name_ru':'Калифорния',
             'description_ky':'Краб таякчалары, кыяр жана масаго менен жеңил ролл.',
             'description_uz':'Краб таёқчалари, бодринг ва масаго билан енгил ролл.',
             'description_ru':'Лёгкий ролл с крабовыми палочками, огурцом и икрой масаго.'},
            {'name':'kalifornia_salmon','price':380,'image':'roll_kalifornia_salmon.jpg',
             'name_ky':'Лосось менен Калифорния','name_uz':'Лосос билан Калифорния','name_ru':'Калифорния с лососем',
             'description_ky':'Классикалык калифорния, лосось жана крем пишик кошулган.',
             'description_uz':'Классик калифорния, лосос ва крем пишлоқ қўшилган.',
             'description_ru':'Классическая калифорния с добавлением лосося и сливочного сыра.'},
            {'name':'fila_gril','price':400,'image':'roll_fila_gril.jpg',
             'name_ky':'Фила гриль','name_uz':'Фила гриль','name_ru':'Фила гриль',
             'description_ky':'Ыссы, сочный ролл — лосось унаги соусу жана кунжут менен.',
             'description_uz':'Иссиқ, сочный ролл — лосос унаги соуси ва кунжут билан.',
             'description_ru':'Запечённый ролл с лососем под соусом унаги и кунжутом.'},
            {'name':'fulkan','price':320,'image':'roll_fulkan.jpg',
             'name_ky':'Лосось менен Фулкан','name_uz':'Лосос билан Фулкан','name_ru':'Фулкан с лососем',
             'description_ky':'Кууруу ролл — лосось, крем пишик жана кыяр, масаго менен.',
             'description_uz':'Қовурилган ролл — лосос, крем пишлоқ ва бодринг, масаго билан.',
             'description_ru':'Жареный ролл с лососем, сливочным сыром и огурцом, икра масаго сверху.'},
            {'name':'salmon_tempura','price':330,'image':'roll_salmon_tempura.jpg',
             'name_ky':'Фила кууруу','name_uz':'Фила қовурилган','name_ru':'Фила жареная',
             'description_ky':'Темпурада хрустящий ролл — назик лосось жана крем пишик менен.',
             'description_uz':'Темпурада хрустящий ролл — нозик лосос ва крем пишлоқ билан.',
             'description_ru':'Хрустящий ролл в темпуре с нежным лососем и сливочным сыром.'},
            {'name':'kalifornia_tempura','price':330,'image':'roll_kalifornia_tempura.jpg',
             'name_ky':'Калифорния кууруу','name_uz':'Калифорния қовурилган','name_ru':'Калифорния жареная',
             'description_ky':'Хрустящий темпурадагы калифорния, унаги соусу жана кунжут менен.',
             'description_uz':'Хрустящий темпурадаги калифорния, унаги соуси ва кунжут билан.',
             'description_ru':'Калифорния в хрустящей темпуре с соусом унаги и кунжутом.'},
            {'name':'chicken_tempura','price':330,'image':'roll_chicken_tempura.jpg',
             'name_ky':'Чикен темпура','name_uz':'Чикен темпура','name_ru':'Чикен темпура',
             'description_ky':'Ысык ролл — тоок филеси хрустящий темпурада, унаги соусу менен.',
             'description_uz':'Иссиқ ролл — товуқ филеси хрустящий темпурада, унаги соуси билан.',
             'description_ru':'Горячий ролл с куриным филе в хрустящей темпуре и соусом унаги.'},
            {'name':'okinava','price':360,'image':'roll_krab_tempura.jpg',
             'name_ky':'Окинава','name_uz':'Окинава','name_ru':'Окинава',
             'description_ky':'Темпурадагы угорь жана краб таякчалары, унаги соусу менен.',
             'description_uz':'Темпурадаги угорь ва краб таёқчалари, унаги соуси билан.',
             'description_ru':'Сытный ролл с угрём и крабовыми палочками в темпуре, с соусом унаги.'},
            {'name':'chicken_xrust','price':280,'image':'roll_chicken_xrust.jpg',
             'name_ky':'Чикен хруст','name_uz':'Чикен хруст','name_ru':'Чикен хруст',
             'description_ky':'Ыстыкталган ролл — тоок, крем пишик, унаги жана шрирача соусу менен.',
             'description_uz':'Дамланган ролл — товуқ, крем пишлоқ, унаги ва шрирача соуси билан.',
             'description_ru':'Запечённый ролл с курицей, сливочным сыром, унаги и шрирача.'},
            {'name':'roll_ugor_zap','price':350,'image':'roll_chickenzap.jpg',
             'name_ky':'Ыстыкталган угорь ролл','name_uz':'Дамланган угорь ролл','name_ru':'Запечённый ролл с угрём',
             'description_ky':'Угорь, крем пишик жана кыяр, унаги соусу жана кунжут менен ыстыкталган.',
             'description_uz':'Угорь, крем пишлоқ ва бодринг, унаги соуси ва кунжут билан дамланган.',
             'description_ru':'Запечённый ролл с угрём, сливочным сыром и огурцом, с соусом унаги.'},
            {'name':'fila_zap','price':330,'image':'roll_chickenzap.jpg',
             'name_ky':'Ыстыкталган фила','name_uz':'Дамланган фила','name_ru':'Запечённая фила',
             'description_ky':'Лосось, крем пишик жана эриген моцарелла менен ыстыкталган ролл.',
             'description_uz':'Лосос, крем пишлоқ ва эриган моцарелла билан дамланган ролл.',
             'description_ru':'Запечённый ролл с лососем, сливочным сыром и тянущейся моцареллой.'},
            {'name':'krab_zap','price':320,'image':'roll_chickenzap.jpg',
             'name_ky':'Ыстыкталган краб','name_uz':'Дамланган краб','name_ru':'Запечённый краб',
             'description_ky':'Тоок жана краб таякчалары пишик капкагынын алдында, унаги соусу менен.',
             'description_uz':'Товуқ ва краб таёқчалари пишлоқ қопқоғи остида, унаги соуси билан.',
             'description_ru':'Сытный ролл с курицей и крабовыми палочками под сырной шапкой.'},
            {'name':'saki_maki','price':180,'image':'roll_mini_salmon.jpg',
             'name_ky':'Саки маки','name_uz':'Саки маки','name_ru':'Саки маки',
             'description_ky':'Назик лосось менен мини ролл. Жеңил жана классикалык даам.',
             'description_uz':'Нозик лосос билан мини ролл. Енгил ва классик таъм.',
             'description_ru':'Мини ролл с нежным лососем. Лёгкий и классический вкус.'},
            {'name':'saki_unagi','price':180,'image':'roll_mini_unagi.jpg',
             'name_ky':'Саки унаги','name_uz':'Саки унаги','name_ru':'Саки унаги',
             'description_ky':'Угорь жана унаги соусунун бай даамы менен мини ролл.',
             'description_uz':'Угорь ва унаги соусининг бой таъми билан мини ролл.',
             'description_ru':'Мини ролл с угрём и насыщенным вкусом соуса унаги.'},
            {'name':'kappa_maki','price':100,'image':'roll_mini_cucumber.jpg',
             'name_ky':'Каппа маки','name_uz':'Каппа маки','name_ru':'Каппа маки',
             'description_ky':'Кыяр менен жаңы жана жеңил ролл. Кошумча катары эң ыңгайлуу.',
             'description_uz':'Бодринг билан янги ва енгил ролл. Қўшимча сифатида энг қулай.',
             'description_ru':'Свежий и лёгкий ролл с огурцом. Отлично подходит как дополнение.'},
            {'name':'sushi_salmon','price':80,'image':'roll_sushi_salmon.jpg',
             'name_ky':'Лосось менен суши','name_uz':'Лосос билан суши','name_ru':'Суши с лососем',
             'description_ky':'Күрүч үстүндө назик лосось кесими менен классикалык суши.',
             'description_uz':'Гуруч устида нозик лосос кесими билан классик суши.',
             'description_ru':'Классические суши с нежным ломтиком лосося на рисе.'},
            {'name':'sushi_unagi','price':95,'image':'roll_sushi_unagi.jpg',
             'name_ky':'Угорь менен суши','name_uz':'Угорь билан суши','name_ru':'Суши с угрём',
             'description_ky':'Угорь, унаги соусу жана кунжут менен суши. Бай жана таттуу даам.',
             'description_uz':'Угорь, унаги соуси ва кунжут билан суши. Бой ва ширин таъм.',
             'description_ru':'Суши с угрём, соусом унаги и кунжутом. Насыщенный сладковатый вкус.'},
            {'name':'baked_sushi','price':90,'image':'roll_baked_sushi.jpg',
             'name_ky':'Ыстыкталган суши (ассорти)','name_uz':'Дамланган суши (ассорти)','name_ru':'Запечённые суши (ассорти)',
             'description_ky':'Ар кандай толтуруу менен ыстыкталган суши ассортиси: лосось, угорь, краб, тоок.',
             'description_uz':'Хар хил тулдирма билан дамланган суши ассортиси: лосос, угорь, краб, товуқ.',
             'description_ru':'Ассорти из запечённых суши: лосось, угорь, краб и курица.'},
            {'name':'shokko_roll','price':250,'image':'roll_sweet_choco.jpg',
             'name_ky':'Шокко ролл','name_uz':'Шокко ролл','name_ru':'Шокко ролл',
             'description_ky':'Банан, крем пишик жана шоколад даамы менен таттуу ролл. Десерт үчүн идеал.',
             'description_uz':'Банан, крем пишлоқ ва шоколад таъми билан ширин ролл. Десерт учун идеал.',
             'description_ru':'Сладкий ролл с бананом, сливочным сыром и шоколадным вкусом.', 'is_new':True},
            {'name':'minari','price':300,'image':'roll_sweet_banana.jpg',
             'name_ky':'Минари','name_uz':'Минари','name_ru':'Минари',
             'description_ky':'Банан, кивидин, ананас жана апельсин менен мейиз ролл, клубника соусунун алдында.',
             'description_uz':'Банан, киви, ананас ва апелсин билан мевали ролл, қулупнай соуси остида.',
             'description_ru':'Фруктовый ролл с бананом, киви, ананасом и апельсином под клубничным соусом.', 'is_new':True},
        ]
    },

    # ───────────────────────── ПИЦЦА ─────────────────────────
    {
        'name': 'pizza', 'icon': '🍕', 'order': 2,
        'name_ky': 'Пиццалар', 'name_uz': 'Пиццалар', 'name_ru': 'Пиццы',
        'description_ky': 'Италиянын классикасы — 34см диаметрдеги ысык пиццалар',
        'description_uz': 'Италиянинг классикаси — 34см диаметрдаги иссиқ пиццалар',
        'description_ru': 'Классика Италии — горячие пиццы диаметром 34см',
        'items': [
            {'name':'verona','price':450,'weight':'34см','image':'pizza_verona.jpg',
             'name_ky':'Верона','name_uz':'Верона','name_ru':'Верона',
             'description_ky':'Тоок филеси, помидор, козу карын, моцарелла пишиги, томат соусу.',
             'description_uz':'Товуқ филеси, помидор, қузиқорин, моцарелла пишлоғи, томат соуси.',
             'description_ru':'Куриное филе, помидоры, грибы, сыр моцарелла, томатный соус.', 'is_popular':True},
            {'name':'pepperoni','price':500,'weight':'34см','image':'pizza_pepperoni.jpg',
             'name_ky':'Пепперони','name_uz':'Пепперони','name_ru':'Пепперони',
             'description_ky':'Колбаса, моцарелла пишиги, томат соусу.',
             'description_uz':'Колбаса, моцарелла пишлоғи, томат соуси.',
             'description_ru':'Колбаса, сыр моцарелла, томатный соус.', 'is_popular':True},
            {'name':'assorti','price':450,'weight':'34см','image':'pizza_assorti.jpg',
             'name_ky':'Ассорти','name_uz':'Ассорти','name_ru':'Ассорти',
             'description_ky':'Тоок филеси, колбаса, уй малынын фарш эти, томат соусу, моцарелла.',
             'description_uz':'Товуқ филеси, колбаса, мол гўшти қиймаси, томат соуси, моцарелла.',
             'description_ru':'Куриное филе, колбаса, говяжий фарш, томатный соус, сыр моцарелла.'},
            {'name':'cesar','price':450,'weight':'34см','image':'pizza_cesar.jpg',
             'name_ky':'Цезарь','name_uz':'Цезарь','name_ru':'Цезарь',
             'description_ky':'Тоок филеси, капыста, ак соус, моцарелла пишиги.',
             'description_uz':'Товуқ филеси, карам, оқ соус, моцарелла пишлоғи.',
             'description_ru':'Куриное филе, капуста, белый соус, сыр моцарелла.'},
            {'name':'meat','price':450,'weight':'34см','image':'pizza_meat.jpg',
             'name_ky':'Эттик пицца','name_uz':'Гўштли пицца','name_ru':'Мясная',
             'description_ky':'Уй малынын фарш эти, томат соусу, моцарелла пишиги.',
             'description_uz':'Мол гўшти қиймаси, томат соуси, моцарелла пишлоғи.',
             'description_ru':'Говяжий фарш, томатный соус, сыр моцарелла.'},
        ]
    },

    # ───────────────────────── WOK ─────────────────────────
    {
        'name': 'wok', 'icon': '🍜', 'order': 3,
        'name_ky': 'WOK', 'name_uz': 'WOK', 'name_ru': 'WOK',
        'description_ky': 'Азия ашканасынын ысык таомдору — соба жана удон',
        'description_uz': 'Осиё ошхонасининг иссиқ таомлари — соба ва удон',
        'description_ru': 'Горячие блюда азиатской кухни — соба и удон',
        'items': [
            {'name':'soba_chicken','price':330,'image':'wok_soba_chicken.jpg',
             'name_ky':'Тоок менен соба','name_uz':'Товуқ билан соба','name_ru':'Соба с курицей',
             'description_ky':'Тоок филеси менен кара буудай лапшасы, ширелуу жашылчалар.',
             'description_uz':'Товуқ филеси билан қора буғдой макарони, шарбатли сабзавотлар.',
             'description_ru':'Лапша соба с куриным филе и сочными овощами.', 'is_popular':True},
            {'name':'soba_salmon','price':380,'image':'wok_soba_salmon.jpg',
             'name_ky':'Лосось менен соба','name_uz':'Лосос билан соба','name_ru':'Соба с лососем',
             'description_ky':'Кара буудай лапшасы назик лосось менен.',
             'description_uz':'Қора буғдой макарони нозик лосос билан.',
             'description_ru':'Лапша соба с нежным лососем.', 'is_popular':True},
            {'name':'udon_chicken','price':310,'image':'wok_udon_chicken.jpg',
             'name_ky':'Тоок менен удон','name_uz':'Товуқ билан удон','name_ru':'Удон с курицей',
             'description_ky':'Жоон буудай лапшасы тоок филеси жана соус менен.',
             'description_uz':'Йўғон буғдой макарони товуқ филеси ва соус билан.',
             'description_ru':'Лапша удон с куриным филе и фирменным соусом.'},
            {'name':'udon_salmon','price':360,'image':'wok_udon_salmon.jpg',
             'name_ky':'Лосось менен удон','name_uz':'Лосос билан удон','name_ru':'Удон с лососем',
             'description_ky':'Жоон буудай лапшасы лосось менен, бай даамда.',
             'description_uz':'Йўғон буғдой макарони лосос билан, бой таъмда.',
             'description_ru':'Лапша удон с лососем, насыщенный вкус.'},
        ]
    },

    # ───────────────────────── СЕТЫ ─────────────────────────
    {
        'name': 'sets', 'icon': '🎁', 'order': 4,
        'name_ky': 'Сеттер', 'name_uz': 'Сетлар', 'name_ru': 'Сеты',
        'description_ky': 'Көп ролл жана пицца — арзан баада сет түрүндө',
        'description_uz': 'Кўп ролл ва пицца — арзон нархда сет шаклида',
        'description_ru': 'Много роллов и пиццы — выгодные комбо-наборы',
        'items': [
            {'name':'love','price':850,'image':'set_love.jpg',
             'name_ky':'Love','name_uz':'Love','name_ru':'Love',
             'description_ky':'Филадельфия, Калифорния, Саки маки, Каппа маки.',
             'description_uz':'Филадельфия, Калифорния, Саки маки, Каппа маки.',
             'description_ru':'Филадельфия, Калифорния, Саки маки, Каппа маки.', 'is_popular':True},
            {'name':'jara','price':1000,'image':'set_jara.jpg',
             'name_ky':'Жара','name_uz':'Жара','name_ru':'Жара',
             'description_ky':'Фила темпура, Калифорния темпура, Чикен темпура.',
             'description_uz':'Фила темпура, Калифорния темпура, Чикен темпура.',
             'description_ru':'Фила темпура, Калифорния темпура, Чикен темпура.'},
            {'name':'dospizza','price':1400,'image':'set_dospizza.jpg',
             'name_ky':'Dos Pizza','name_uz':'Dos Pizza','name_ru':'Dos Pizza',
             'description_ky':'Верона пиццасы, Ыстыкталган фила, Чикен хруст, Ыстыкталган угорь + 1л кола.',
             'description_uz':'Верона пиццаси, Дамланган фила, Чикен хруст, Дамланган угорь + 1л кола.',
             'description_ru':'Пицца Верона, Запечённая Фила, Чикен хруст, Запечённый угорь + кола 1л.', 'is_popular':True},
            {'name':'nabor_sushi','price':800,'image':'set_nabor.jpg',
             'name_ky':'Суши топтому','name_uz':'Суши тўплами','name_ru':'Набор суши',
             'description_ky':'Ыстыкталган угорь, лосось, краб, тоок, суши лосось, суши угорь (12 даана).',
             'description_uz':'Дамланган угорь, лосос, краб, товуқ, суши лосос, суши угорь (12 дона).',
             'description_ru':'Запечённый угорь, лосось, краб, курица, суши лосось, суши угорь (12 шт).'},
            {'name':'mix','price':1100,'image':'set_mix.jpg',
             'name_ky':'Микс','name_uz':'Микс','name_ru':'Микс',
             'description_ky':'Фила, Угорь, Ыстыкталган фила, Калифорния темпура.',
             'description_uz':'Фила, Угорь, Дамланган фила, Калифорния темпура.',
             'description_ru':'Фила, Угорь, Запечённая Фила, Калифорния темпура.'},
            {'name':'threepoems','price':1200,'image':'set_threepoems.jpg',
             'name_ky':'Үч элемент','name_uz':'Уч элемент','name_ru':'Три стихии',
             'description_ky':'Лосось менен вулкан, Фила темпура, Ассорти пицца + 1л кола.',
             'description_uz':'Лосос билан вулкан, Фила темпура, Ассорти пицца + 1л кола.',
             'description_ru':'Вулкан с лососем, Фила темпура, Пицца ассорти + кола 1л.'},
            {'name':'para','price':980,'image':'set_para.jpg',
             'name_ky':'Идеал жуп','name_uz':'Идеал жуфт','name_ru':'Идеальная пара',
             'description_ky':'Ыстыкталган угорь, Чикен хруст, Фри, Пышик нан.',
             'description_uz':'Дамланган угорь, Чикен хруст, Фри, Пишлоқли нон.',
             'description_ru':'Запечённый угорь, Чикен хруст, Фри, Сырный хлеб.'},
            {'name':'malshish','price':2300,'image':'set_malshish.jpg',
             'name_ky':'Жигиттер кечеси','name_uz':'Йигитлар кечаси','name_ru':'Мальчишник',
             'description_ky':'Чикен хруст, Чикен темпура, Ыстыкталган угорь, Калифорния, Филадельфия, суши лосось/угорь, Пепперони пицца + 2л кола.',
             'description_uz':'Чикен хруст, Чикен темпура, Дамланган угорь, Калифорния, Филадельфия, суши лосос/угорь, Пепперони пицца + 2л кола.',
             'description_ru':'Чикен хруст, Чикен темпура, Запечённый угорь, Калифорния, Филадельфия, суши лосось/угорь, Пицца пепперони + кола 2л.'},
        ]
    },

    # ───────────────────────── СНЕКИ ─────────────────────────
    {
        'name': 'snacks', 'icon': '🍟', 'order': 5,
        'name_ky': 'Снектер', 'name_uz': 'Снеклар', 'name_ru': 'Снеки',
        'description_ky': 'Тез тамактануу үчүн даамдуу кошумчалар',
        'description_uz': 'Тез тамаклaниш учун мазали қўшимчалар',
        'description_ru': 'Вкусные закуски и дополнения к основным блюдам',
        'items': [
            {'name':'garlic_bread','price':120,'image':'snack_garlic_bread.jpg',
             'name_ky':'Сарымсак нан','name_uz':'Саримсоқли нон','name_ru':'Чесночный хлеб',
             'description_ky':'Сарымсак менен кытыр нан, эриген пышик менен.',
             'description_uz':'Саримсоқ билан хрустящий нон, эриган пишлоқ билан.',
             'description_ru':'Хрустящий хлеб с чесноком и плавленым сыром.'},
            {'name':'strips','price':280,'weight':'10','weight_unit':'dona',
             'price_2':250,'weight_2':'6','image':'snack_strips.jpg',
             'name_ky':'Стрипстер','name_uz':'Стрипслар','name_ru':'Стрипсы',
             'description_ky':'Кытыр тоок стрипстери, соус менен.',
             'description_uz':'Хрустящий товуқ стрипслари, соус билан.',
             'description_ru':'Хрустящие куриные стрипсы, с соусом.', 'is_popular':True},
            {'name':'naggets','price':250,'image':'snack_naggets.jpg',
             'name_ky':'Наггетс','name_uz':'Наггетс','name_ru':'Нагетсы',
             'description_ky':'Кытыр тоок наггетстери, соус менен.',
             'description_uz':'Хрустящий товуқ наггетслари, соус билан.',
             'description_ru':'Хрустящие куриные наггетсы, с соусом.'},
            {'name':'wings','price':300,'weight':'6','weight_unit':'dona',
             'price_2':500,'weight_2':'10','price_3':700,'weight_3':'12',
             'image':'snack_wings.jpg',
             'name_ky':'Канаттар','name_uz':'Қанотлар','name_ru':'Крылышки',
             'description_ky':'Ысыкталган тоок канаттары, фирмалык соус менен.',
             'description_uz':'Қовурилган товуқ қанотлари, фирма соуси билан.',
             'description_ru':'Жареные куриные крылышки, фирменный соус.'},
            {'name':'fri','price':150,'image':'snack_fri.jpg',
             'name_ky':'Фри','name_uz':'Фри','name_ru':'Фри',
             'description_ky':'Алтын ренк, кытыр картошка фри, туздалган.',
             'description_uz':'Олтин ранг, хрустящий картошка фри, тузланган.',
             'description_ru':'Золотистый, хрустящий картофель фри, с солью.', 'is_popular':True},
            {'name':'potato_village','price':150,'image':'snack_potato_village.jpg',
             'name_ky':'Дыйкан стилинде','name_uz':'Деҳқон услубида','name_ru':'По-деревенски',
             'description_ky':'Дыйкан стилиндеги картошка кесимдери, чегерилген.',
             'description_uz':'Деҳқон услубидаги картошка бўлаклари, қовурилган.',
             'description_ru':'Картофель дольками по-деревенски, жареный.'},
            {'name':'cheese_balls','price':150,'image':'snack_cheese_balls.jpg',
             'name_ky':'Пышик шарлары','name_uz':'Пишлоқ шарлари','name_ru':'Сырные шарики',
             'description_ky':'Эриген пышик ичинде, кытыр тыштан.',
             'description_uz':'Эриган пишлоқ ичида, хрустящий ташдан.',
             'description_ru':'Хрустящие шарики с тянущимся сыром внутри.'},
        ]
    },

    # ───────────────────────── ФАСТФУД ─────────────────────────
    {
        'name': 'fastfood', 'icon': '🍔', 'order': 6,
        'name_ky': 'Фастфуд', 'name_uz': 'Fast Food', 'name_ru': 'Фастфуд',
        'description_ky': 'Тез жана даамдуу — бургерлер жана шаурма',
        'description_uz': 'Тез ва мазали — бургерлар ва шаурма',
        'description_ru': 'Быстро и вкусно — бургеры и шаурма',
        'items': [
            {'name':'hotdog','price':120,'image':'fastfood_hotdog.jpg',
             'name_ky':'Хот-дог','name_uz':'Хот-дог','name_ru':'Хот-дог',
             'description_ky':'Тоок сосискасы, жаңы жашылчалар жана соустар менен нан.',
             'description_uz':'Товуқ сосискаси, янги сабзавотлар ва соуслар билан нон.',
             'description_ru':'Булочка с куриной сосиской, свежими овощами и соусами.'},
            {'name':'burger_classic','price':180,'image':'fastfood_burger_classic.jpg',
             'name_ky':'Классикалык бургер','name_uz':'Классик бургер','name_ru':'Бургер классический',
             'description_ky':'Ширелуу уй малынын бургери жашылчалар жана фирмалык соустар менен.',
             'description_uz':'Шарбатли мол гўшти бургери сабзавотлар ва фирма соуслари билан.',
             'description_ru':'Сочный говяжий бургер с овощами и фирменными соусами.', 'is_popular':True},
            {'name':'chicken_burger','price':250,'image':'fastfood_chicken_burger.jpg',
             'name_ky':'Чикен бургер','name_uz':'Чикен бургер','name_ru':'Чиккен бургер',
             'description_ky':'Тоок филеси, чеддер пышик, жашылчалар жана пышик-сарымсак соусу менен бургер.',
             'description_uz':'Товуқ филеси, чеддер пишлоғи, сабзавотлар ва пишлоқ-саримсоқ соуси билан бургер.',
             'description_ru':'Бургер с куриным филе, сыром чеддер, овощами и сырно-чесночным соусом.', 'is_popular':True},
            {'name':'fish_burger','price':280,'image':'fastfood_fish_burger.jpg',
             'name_ky':'Балык бургер','name_uz':'Балиқ бургер','name_ru':'Фиш бургер',
             'description_ky':'Балык котлети, чеддер пышик, жашылчалар жана барбекю соусу менен бургер.',
             'description_uz':'Балиқ котлети, чеддер пишлоғи, сабзавотлар ва барбекю соуси билан бургер.',
             'description_ru':'Бургер с рыбной котлетой, сыром чеддер и соусами барбекю.'},
            {'name':'shaurma_classic','price':220,'image':'fastfood_shaurma.jpg',
             'name_ky':'Классикалык шаурма','name_uz':'Классик шаурма','name_ru':'Шаурма классическая',
             'description_ky':'Лаваш уй малынын эти, жаңы жашылчалар жана классикалык соустар менен.',
             'description_uz':'Лаваш мол гўшти, янги сабзавотлар ва классик соуслар билан.',
             'description_ru':'Лаваш с говядиной, свежими овощами и классическими соусами.', 'is_popular':True},
            {'name':'shaurma_cheese','price':250,'image':'fastfood_shaurma_cheese.jpg',
             'name_ky':'Пышик шаурма','name_uz':'Пишлоқли шаурма','name_ru':'Шаурма сырная',
             'description_ky':'Пышик лаваш уй малынын эти, жашылчалар жана назик пышик соусу менен.',
             'description_uz':'Пишлоқли лаваш мол гўшти, сабзавотлар ва нозик пишлоқ соуси билан.',
             'description_ru':'Сырный лаваш с говядиной, овощами и нежным сырным соусом.', 'is_new':True},
        ]
    },

    # ───────────────────────── МОРОЖЕНОЕ ─────────────────────────
    {
        'name': 'icecream', 'icon': '🍦', 'order': 7,
        'name_ky': 'Балмуздак', 'name_uz': 'Музқаймоқ', 'name_ru': 'Мороженое',
        'description_ky': 'Муздак жана таттуу — ар кандай даамдар',
        'description_uz': 'Музли ва ширин — ҳар хил таъмлар',
        'description_ru': 'Холодное и сладкое — разные вкусы',
        'items': [
            {'name':'rojok','price':30,'image':'icecream_rojok.jpg',
             'name_ky':'Рожок','name_uz':'Рожок','name_ru':'Рожок',
             'description_ky':'Рожоктогу классикалык балмуздак.',
             'description_uz':'Рожокдаги классик музқаймоқ.',
             'description_ru':'Классическое мороженое в рожке.'},
            {'name':'stakan','price':60,'image':'icecream_stakan.jpg',
             'name_ky':'Стакан','name_uz':'Стакан','name_ru':'Стакан',
             'description_ky':'Стакандагы балмуздак.',
             'description_uz':'Стакандаги музқаймоқ.',
             'description_ru':'Мороженое в стакане.'},
            {'name':'fruit_icecream','price':150,'image':'icecream_fruit.jpg',
             'name_ky':'Мейиз балмуздак','name_uz':'Мевали музқаймоқ','name_ru':'Фруктовое',
             'description_ky':'Жаңы мейиздер менен балмуздак.',
             'description_uz':'Янги мевалар билан музқаймоқ.',
             'description_ru':'Мороженое со свежими фруктами.', 'is_popular':True},
        ]
    },

    # ───────────────────────── СОУСЫ ─────────────────────────
    {
        'name': 'sauces', 'icon': '🥫', 'order': 8,
        'name_ky': 'Соустар', 'name_uz': 'Соуслар', 'name_ru': 'Соусы',
        'description_ky': 'Бардык таомдор үчүн фирмалык соустар',
        'description_uz': 'Барча таомлар учун фирма соуслари',
        'description_ru': 'Фирменные соусы к любым блюдам',
        'items': [
            {'name':'cheese_sauce','price':30,'image':'sauce_cheese.jpg',
             'name_ky':'Пышик соусу','name_uz':'Пишлоқли соус','name_ru':'Сырный соус',
             'description_ky':'Назик жана крем пышик соусу.',
             'description_uz':'Нозик ва крем пишлоқли соус.',
             'description_ru':'Нежный сливочно-сырный соус.'},
            {'name':'garlic_sauce','price':30,'image':'sauce_garlic.jpg',
             'name_ky':'Сарымсак соусу','name_uz':'Саримсоқли соус','name_ru':'Чесночный соус',
             'description_ky':'Ачуу сарымсак даамы менен соус.',
             'description_uz':'Аччиқ саримсоқ таъми билан соус.',
             'description_ru':'Острый чесночный соус.'},
            {'name':'ketchup','price':30,'image':'sauce_ketchup.jpg',
             'name_ky':'Кетчуп','name_uz':'Кетчуп','name_ru':'Кетчуп',
             'description_ky':'Классикалык томат кетчуп.',
             'description_uz':'Классик томат кетчуп.',
             'description_ru':'Классический томатный кетчуп.'},
            {'name':'barbecue','price':30,'image':'sauce_barbecue.jpg',
             'name_ky':'Барбекю','name_uz':'Барбекю','name_ru':'Барбекю',
             'description_ky':'Тутатылган барбекю соусу.',
             'description_uz':'Тутатилган барбекю соуси.',
             'description_ru':'Дымный соус барбекю.'},
        ]
    },

    # ───────────────────────── МИЛКШЕЙКИ ─────────────────────────
    {
        'name': 'milkshakes', 'icon': '🥤', 'order': 9,
        'name_ky': 'Милкшейктер', 'name_uz': 'Милкшейклар', 'name_ru': 'Милкшейки',
        'description_ky': 'Кочкул, муздак жана таттуу коктейлдер',
        'description_uz': 'Қалин, муздай ва ширин коктейллар',
        'description_ru': 'Густые, холодные и сладкие коктейли',
        'items': [
            {'name':'milkshake_chocolate','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'milkshake_chocolate.jpg',
             'name_ky':'Шоколаддуу','name_uz':'Шоколадли','name_ru':'Шоколадный',
             'description_ky':'Бай шоколад даамы менен кочкул милкшейк.',
             'description_uz':'Бой шоколад таъми билан қалин милкшейк.',
             'description_ru':'Классический густой милкшейк с насыщенным шоколадным вкусом.', 'is_popular':True},
            {'name':'milkshake_pineapple','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'milkshake_pineapple.jpg',
             'name_ky':'Ананастуу','name_uz':'Ananasли','name_ru':'Ананасовый',
             'description_ky':'Жаңы тропикалык ананас даамы — жеңил жана сергиткич.',
             'description_uz':'Янги тропик ananas таъми — енгил ва сергитувчи.',
             'description_ru':'Свежий тропический вкус спелого ананаса — легкий и освежающий.'},
            {'name':'milkshake_oreo','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'milkshake_oreo.jpg',
             'name_ky':'Орео','name_uz':'Орео','name_ru':'Орео',
             'description_ky':'Орео кесимдери менен крем милкшейк — таттуу жана кочкул.',
             'description_uz':'Орео бўлаклари билан крем милкшейк — ширин ва қалин.',
             'description_ru':'Сливочный милкшейк с кусочками Oreo — сладкий и густой.'},
            {'name':'milkshake_strawberry','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'milkshake_strawberry.jpg',
             'name_ky':'Жер мурут','name_uz':'Қулупнайли','name_ru':'Клубничный',
             'description_ky':'Назик жер мурут милкшейки, жумшак мейиз даамы менен.',
             'description_uz':'Нозик қулупнайли милкшейк, юмшоқ мева таъми билан.',
             'description_ru':'Нежный клубничный милкшейк с мягким ягодным вкусом.', 'is_popular':True},
            {'name':'milkshake_blackberry','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'milkshake_blackberry.jpg',
             'name_ky':'Кара карагат','name_uz':'Қора смородина','name_ru':'Чёрная смородина',
             'description_ky':'Кара карагаттын ачык даамы, бир аз кычкыл-таттуу.',
             'description_uz':'Қора смородинанинг ёрқин таъми, бироз нордон-ширин.',
             'description_ru':'Яркий вкус чёрной смородины, слегка кисло-сладкий.'},
        ]
    },

    # ───────────────────────── НАПИТКИ ─────────────────────────
    {
        'name': 'drinks', 'icon': '🧋', 'order': 10,
        'name_ky': 'Суусундуктар', 'name_uz': 'Ичимликлар', 'name_ru': 'Напитки',
        'description_ky': 'Мохито жана бабл ти — муздак жана сергиткич',
        'description_uz': 'Мохито ва бабл ти — музли ва сергитувчи',
        'description_ru': 'Мохито и бабл ти — холодные и освежающие',
        'items': [
            {'name':'mojito_classic','price':100,'weight':'0.5л','price_2':150,'weight_2':'0.7л','image':'drink_mojito_classic.jpg',
             'name_ky':'Классикалык мохито','name_uz':'Классик мохито','name_ru':'Мохито классический',
             'description_ky':'Жалбыз жана лимон менен сергиткич суусундук.',
             'description_uz':'Ялпиз ва лимон билан сергитувчи ичимлик.',
             'description_ru':'Освежающий напиток с мятой и лаймом.', 'is_popular':True},
            {'name':'mojito_strawberry','price':100,'weight':'0.5л','price_2':150,'weight_2':'0.7л','image':'drink_mojito_strawberry.jpg',
             'name_ky':'Жер мурут мохито','name_uz':'Қулупнайли мохито','name_ru':'Мохито клубничный',
             'description_ky':'Жер мурут даамы менен сергиткич мохито.',
             'description_uz':'Қулупнай таъми билан сергитувчи мохито.',
             'description_ru':'Клубничный освежающий мохито.'},
            {'name':'mojito_pineapple','price':100,'weight':'0.5л','price_2':150,'weight_2':'0.7л','image':'drink_mojito_pineapple.jpg',
             'name_ky':'Ананас мохито','name_uz':'Ananasли мохито','name_ru':'Мохито ананасовый',
             'description_ky':'Ананас даамы менен тропикалык мохито.',
             'description_uz':'Ananas таъми билан тропик мохито.',
             'description_ru':'Ананасовый тропический мохито.'},
            {'name':'mojito_blackcurrant','price':100,'weight':'0.5л','price_2':150,'weight_2':'0.7л','image':'drink_mojito_blackcurrant.jpg',
             'name_ky':'Кара карагат мохито','name_uz':'Қора смородинали мохито','name_ru':'Мохито чёрная смородина',
             'description_ky':'Кара карагат даамы менен сергиткич мохито.',
             'description_uz':'Қора смородина таъми билан сергитувчи мохито.',
             'description_ru':'Освежающий мохито со вкусом чёрной смородины.'},
            {'name':'bubble_caramel','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'drink_bubble_caramel.jpg',
             'name_ky':'Карамель бабл ти','name_uz':'Карамель бабл ти','name_ru':'Бабл ти карамель',
             'description_ky':'Карамель даамы менен бабл ти, желе шарлары менен.',
             'description_uz':'Карамель таъми билан бабл ти, желе шарлари билан.',
             'description_ru':'Бабл ти со вкусом карамели и желейными шариками.'},
            {'name':'bubble_strawberry','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'drink_bubble_strawberry.jpg',
             'name_ky':'Жер мурут бабл ти','name_uz':'Қулупнайли бабл ти','name_ru':'Бабл ти клубника',
             'description_ky':'Жер мурут даамы менен жеңил бабл ти.',
             'description_uz':'Қулупнай таъми билан енгил бабл ти.',
             'description_ru':'Лёгкий бабл ти со вкусом клубники.', 'is_popular':True},
            {'name':'bubble_blackberry','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'drink_bubble_blackberry.jpg',
             'name_ky':'Кара карагат бабл ти','name_uz':'Қора смородинали бабл ти','name_ru':'Бабл ти смородина',
             'description_ky':'Кара карагат даамы менен бабл ти.',
             'description_uz':'Қора смородина таъми билан бабл ти.',
             'description_ru':'Бабл ти со вкусом чёрной смородины.'},
            {'name':'bubble_pineapple','price':250,'weight':'0.5л','price_2':290,'weight_2':'0.7л','image':'drink_bubble_pineapple.jpg',
             'name_ky':'Ананас бабл ти','name_uz':'Ananasли бабл ти','name_ru':'Бабл ти ананас',
             'description_ky':'Тропикалык ананас даамы менен бабл ти.',
             'description_uz':'Тропик ananas таъми билан бабл ти.',
             'description_ru':'Тропический бабл ти со вкусом ананаса.'},
        ]
    },

    # ───────────────────────── ЧАИ ─────────────────────────
    {
        'name': 'tea', 'icon': '🍵', 'order': 11,
        'name_ky': 'Чайлар', 'name_uz': 'Чойлар', 'name_ru': 'Чаи',
        'description_ky': 'Жылуу жана даамдуу чайлар, ар кандай маяк менен',
        'description_uz': 'Иссиқ ва мазали чойлар, ҳар хил мевалар билан',
        'description_ru': 'Тёплые и ароматные чаи с разными вкусами',
        'items': [
            {'name':'tea_simple','price':20,'image':'tea_simple.jpg',
             'name_ky':'Жөнөкөй чай','name_uz':'Оддий чой','name_ru':'Чай обычный',
             'description_ky':'Классикалык кара чай.',
             'description_uz':'Классик қора чой.',
             'description_ru':'Классический чёрный чай.'},
            {'name':'tea_lemon','price':80,'image':'tea_lemon.jpg',
             'name_ky':'Лимондуу чай','name_uz':'Limonli чой','name_ru':'Чай с лимоном',
             'description_ky':'Жаңы лимон менен сергиткич чай.',
             'description_uz':'Янги limon билан сергитувчи чой.',
             'description_ru':'Освежающий чай со свежим лимоном.'},
            {'name':'tea_mint','price':80,'image':'tea_mint.jpg',
             'name_ky':'Жалбыз чай','name_uz':'Ялпиз чой','name_ru':'Чай с мятой',
             'description_ky':'Жалбыздын сергиткич даамы менен чай.',
             'description_uz':'Ялпизнинг сергитувчи таъми билан чой.',
             'description_ru':'Чай с освежающим вкусом мяты.'},
            {'name':'tea_karkade','price':150,'image':'tea_karkade.jpg',
             'name_ky':'Каркаде чай','name_uz':'Карkade чой','name_ru':'Чай Каркаде',
             'description_ky':'Кызыл каркаде гүлдөрүнөн жасалган кычкыл-таттуу чай.',
             'description_uz':'Қизил карkade гулидан тайёрланган нордон-ширин чой.',
             'description_ru':'Кисло-сладкий чай из лепестков каркаде.'},
            {'name':'tea_strawberry','price':150,'image':'tea_strawberry.jpg',
             'name_ky':'Мейиз чай','name_uz':'Мевали чой','name_ru':'Чай ягодный',
             'description_ky':'Мейиз даамы менен жыпар жыттуу чай.',
             'description_uz':'Мева таъми билан хушбўй чой.',
             'description_ru':'Ароматный чай со вкусом ягод.'},
            {'name':'tea_ginger','price':150,'image':'tea_ginger.jpg',
             'name_ky':'Зимбир чай','name_uz':'Зира чой','name_ru':'Чай имбирный',
             'description_ky':'Зимбирдин ачуу-жылуу даамы менен чай.',
             'description_uz':'Зиранинг аччиқ-иссиқ таъми билан чой.',
             'description_ru':'Чай с пряным согревающим имбирём.'},
            {'name':'tea_blackcurrant','price':150,'image':'tea_blackberry.jpg',
             'name_ky':'Кара карагат чай','name_uz':'Қора смородина чой','name_ru':'Чай чёрная смородина',
             'description_ky':'Кара карагаттын бай даамы менен чай.',
             'description_uz':'Қора смородинанинг бой таъми билан чой.',
             'description_ru':'Чай с насыщенным вкусом чёрной смородины.'},
            {'name':'tea_pineapple','price':150,'image':'tea_pineapple.jpg',
             'name_ky':'Ананас чай','name_uz':'Ananas чой','name_ru':'Ананасовый чай',
             'description_ky':'Тропикалык ананас даамы менен чай.',
             'description_uz':'Тропик ananas таъми билан чой.',
             'description_ru':'Чай с тропическим вкусом ананаса.'},
            {'name':'tea_tashkent','price':150,'image':'tea_tashkent.jpg',
             'name_ky':'Ташкент чай','name_uz':'Тошкент чойи','name_ru':'Ташкентский чай',
             'description_ky':'Атайын курама жыпар жыттуу чай.',
             'description_uz':'Махсус таркибли хушбўй чой.',
             'description_ru':'Ароматный чай по особому рецепту.'},
        ]
    },
]


class Command(BaseCommand):
    help = 'Eski barcha menyu ma\'lumotlarini o\'chirib, yangisini (Food City) yuklaydi'

    def add_arguments(self, parser):
        parser.add_argument(
            '--keep-old',
            action='store_true',
            help='Eski ma\'lumotlarni o\'chirmaslik (faqat yangisini qo\'shish)'
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING('\n🍽️  Food City — Menyuni yangilash boshlandi...\n'))

        if not options['keep_old']:
            old_items = MenuItem.objects.count()
            old_cats  = Category.objects.count()
            MenuItem.objects.all().delete()
            Category.objects.all().delete()
            self.stdout.write(self.style.WARNING(
                f'  🗑️  Eski ma\'lumotlar o\'chirildi: {old_cats} kategoriya, {old_items} taom\n'
            ))

        cats_created, items_created = 0, 0

        for cat_data in DATA:
            items = cat_data.pop('items', [])
            cat_slug = cat_data['name']

            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            if created:
                cats_created += 1
                self.stdout.write(f'  ✅ Категория: {cat}')

                # Kategoriya cover rasmini biriktirish
                cat_image_name = CATEGORY_IMAGES.get(cat_slug)
                if cat_image_name:
                    cat_img_path = cat_img(cat_image_name)
                    if cat_img_path:
                        with open(cat_img_path, 'rb') as f:
                            cat.image.save(cat_image_name, File(f), save=True)
            else:
                self.stdout.write(f'  ⏭️  Мавжуд: {cat}')

            for item_data in items:
                image_file = item_data.pop('image', None)
                defaults = {
                    'price':          item_data.get('price', 0),
                    'weight':         item_data.get('weight', ''),
                    'weight_unit':    item_data.get('weight_unit', ''),
                    'price_2':        item_data.get('price_2'),
                    'weight_2':       item_data.get('weight_2', ''),
                    'price_3':        item_data.get('price_3'),
                    'weight_3':       item_data.get('weight_3', ''),
                    'name_ky':        item_data.get('name_ky', ''),
                    'name_uz':        item_data.get('name_uz', ''),
                    'name_ru':        item_data.get('name_ru', ''),
                    'description_ky': item_data.get('description_ky', ''),
                    'description_uz': item_data.get('description_uz', ''),
                    'description_ru': item_data.get('description_ru', ''),
                    'is_popular':     item_data.get('is_popular', False),
                    'is_new':         item_data.get('is_new', False),
                    'is_available':   True,
                }

                obj, item_created = MenuItem.objects.get_or_create(
                    name=item_data['name'],
                    category=cat,
                    defaults=defaults
                )

                # Rasmni biriktirish
                if item_created and image_file:
                    img_path = img(image_file)
                    if img_path:
                        with open(img_path, 'rb') as f:
                            obj.image.save(image_file, File(f), save=True)

                if item_created:
                    items_created += 1

        self.stdout.write(self.style.SUCCESS(
            f'\n✨ Тайёр! {cats_created} категория, {items_created} таом қўшилди.\n'
            f'   Admin: http://127.0.0.1:8000/admin/\n'
            f'   Sayt:  http://127.0.0.1:8000/\n'
        ))
