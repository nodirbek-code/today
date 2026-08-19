# Today.uz — O'quv markazi tizimi

Bitta Django backend orqali ishlaydigan 3 ta bog'langan sayt:

| Sayt  | Vazifasi |
|---|---|
| Vizit sayt | Marketing, kurslar, ariza qoldirish (Lead) |
| Onlayn ta'lim (LMS) | Video darslar, testlar, uy vazifalari |
| ERP | Guruhlar, to'lovlar, davomat, xodimlar |
| API | Barcha frontendlar murojaat qiladigan yagona backend |

## Arxitektura

Uchala sayt ham **bitta Django loyiha** va **bitta PostgreSQL baza**dan foydalanadi.


- **`core`** — `Course` va `Branch` markaziy modellar, uchala app ham shu yerdan
  import qiladi. `landing`, `lms`, `erp` bir-birini bevosita import qilmaydi —
  bu circular import muammosini oldini oladi.
- **`users`** — hamma joyda bitta `User` modeli ishlatiladi, faqat `role`
  maydoni orqali farqlanadi (student / teacher / manager / admin).

## O'rnatish

```bash
python -m venv venv
Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate

python manage.py createsuperuser

python manage.py runserver

