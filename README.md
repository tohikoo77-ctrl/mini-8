# Django Docker Starter

Oddiy, tez va Docker bilan ishlaydigan Django loyihasi.  
Yangi REST API, backend yoki o‘quv loyihasi uchun ideal boshlang‘ich nuqta!

![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)

## Xususiyatlari

- Python 3.13
- Django 5.x
- SQLite (boshlang‘ich uchun, keyin PostgreSQL ga oson o‘tish mumkin)
- Toliq Docker & docker-compose bilan ishlaydi
- Volume orqali hot-reload (kod o‘zgarsa avto yangilanadi)
- .env fayl orqali barcha sozlamalar

## Tez ishga tushirish

## Windows CMD uchun: 0 dan loyihani ishga tushirish (boshidan)

Agar siz Windows’da bo‘lsangiz va CMD (qora oyna) ishlatayotgan bo‘lsangiz — quyidagi qadamlarni **tartib bilan** nusxa oling va bajaring:

```cmd
## Windows CMD uchun: 0 dan loyihani ishga tushirish (venv bilan)

Agar siz Docker o‘rnatmagan bo‘lsangiz yoki oddiy usulda ishlatmoqchi bo‘lsangiz — quyidagi qadamlarni **tartib bilan** bajaring:

```cmd
:: 1. Loyihani clone qilish
git clone https://github.com/username/django-docker.git
cd django-docker

:: 2. Virtual environment yaratish
python -m venv venv

:: 3. Virtual environmentni faollashtirish
venv\Scripts\activate

:: 4. Kerakli paketlarni o‘rnatish
pip install -r requirements.txt

:: 5. Birinchi marta migratsiyalarni qo‘llash
python manage.py migrate

:: 6. Admin (superuser) yaratish
python manage.py createsuperuser

:: 7. Serverni ishga tushirish
python manage.py runserver

:: 8. Tayyor! Brauzerda oching:
::    http://localhost:8000
::    http://localhost:8000/admin/


## Qo‘shimcha foydali CMD buyruqlar

:: Containerlar holatini ko‘rish
docker ps

:: Loglarni jonli ko‘rish (xato bo‘lsa shu yerda chiqadi)
docker logs django_api -f

:: Container ichiga kirish (bash terminal)
docker exec -it django_api bash

:: Loyihani to‘xtatish
docker-compose down

:: To‘liq tozalab, yangidan boshlash uchun
docker-compose down -v --rmi all


# StroyOptTorg Backend

Bu loyiha qurilish materiallarini ulgurji savdosi uchun yozilgan backend hisoblanadi.  
Backend Django va Django Rest Framework asosida yozilgan va frontend bilan REST API orqali ishlash uchun mo‘ljallangan.

Loyiha Figma dizayn asosida ishlab chiqilgan:  
[StroyOptTorg Figma](https://www.figma.com/design/daHH2coP4k2Nni53MIB3FS/СтройОптТорг-~30000-45000)

---

## Loyihada nima bor

### Foydalanuvchilar
- Telefon raqam orqali avtorizatsiya
- OTP orqali login / ro‘yxatdan o‘tish
- Profilni ko‘rish va tahrirlash
- Bir nechta manzillar qo‘shish va boshqarish

### Mahsulotlar
- Kategoriyalar
- Brendlar
- O‘lchov birliklari
- Mahsulotlar
- Mahsulot rasmlari va texnik tavsiflar
- Mahsulotga baho va izohlar
- Sevimli mahsulotlar (liked products)
- Mahsulotlarni solishtirish

### Savat va Buyurtmalar
- Savat (cart)
- Buyurtma yaratish
- Buyurtma holatlari:
  - yangi
  - ko‘rib chiqilmoqda
  - tugallangan
  - bekor qilingan

### Aksiyalar va Promo-kodlar
- Aksiyalar (foizli yoki fiks chegirma)
- Promo-kodlar va ularni ishlatish
- Promo-kod cheklovlari (user, summa, muddat)
- Chegirmalarni qo‘llash logikasi

### Yangiliklar
- Yangiliklar ro‘yxati
- Yangilik turlari
- Yangiliklarni turiga qarab filterlash
- Izohlar va baholar
- Email obunachilar

---

## API Endpoint’lar

### Auth / Foydalanuvchi

POST /auth/send-otp/
POST /auth/login/
POST /auth/logout/
POST /auth/password-reset-request/
POST /auth/password-reset-confirm/
POST /register/
POST /verify-otp/
POST /change-password/


### Profil

GET /profile/
PUT /profile/


##Bosh sahifa uchun ma’lumotlar:

latest_news, new_products, active_promotions, categories, statistics.


### Kategoriyalar

GET /categories/


### Mahsulotlar

GET /products/
GET /products/<id>/
GET /products/compare/



### Aksiyalar

GET /promotions/
GET /promotions/<id>/



### Yangiliklar

GET /news/
POST /news/create/
GET /news/<id>/
PUT /news/<id>/update/
DELETE /news/<id>/delete/



#### Yangilik turlari

GET /news-types/
POST /news-types/create/
GET /news-types/<id>/
PUT /news-types/<id>/update/
DELETE /news-types/<id>/delete/



#### Yangiliklarni filterlash

GET /news/filter/?type=<news_type_id>


### Izohlar (Reviews)

GET /reviews/
POST /reviews/
GET /reviews/<id>/
PUT /reviews/<id>/update/
DELETE /reviews/<id>/delete/



### Sevimli mahsulotlar(Liked products)

GET /liked-products/
POST /liked-products/
DELETE /liked-products/<id>/



### Foydalanuvchi manzillari (auth kerak)

GET /addresses/
POST /addresses/
GET /addresses/<id>/
PUT /addresses/<id>/
DELETE /addresses/<id>/



### Buyurtmalar

POST /orders/create/


Virtual muhit yaratish:

python -m venv venv
source venv/bin/activate

Kerakli kutubxonalarni o‘rnatish:
pip install -r requirements.txt

Migratsiya:
python manage.py makemigrations
python manage.py migrate

Superuser yaratish:
python manage.py createsuperuser

Serverni ishga tushirish:
python manage.py runserver

Media fayllar

Mahsulotlar, yangiliklar, brendlar va aksiyalar uchun rasm yuklash mavjud

MEDIA_ROOT va MEDIA_URL sozlangan bo‘lishi kerak

Loyiha holati

Backend ishlaydi va frontend bilan integratsiya qilishga tayyor.
Kelajakda qo‘shimcha funksiyalar qo‘shilishi mumkin.