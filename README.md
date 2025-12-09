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