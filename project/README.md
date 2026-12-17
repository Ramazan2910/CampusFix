# CampusFix

**Kampus problemlərinin qeydiyyatı və izlənməsi sistemi**  
Bir problem. Bir müraciət. Bir həll.

AzTU · Müasir proqram təminatı mühəndisliyi · M666a1 · İntellektual sistemlər

Студент выбирает помещение на модели корпуса, регистрирует поломку или подтверждает существующую. Технический сотрудник ведёт общую очередь до ремонта. Оба студента видят результат и историю статусов.

## Windows 10/11

1. Установите Python 3.12 x64 с [python.org](https://www.python.org/downloads/windows/). Включите **Add Python to PATH**. Распакуйте ZIP в доступную для записи папку, например C:\CampusFix.
2. Запустите **setup.bat**. Для установки зависимостей нужен интернет. Скрипт создаст .venv, скопирует .env.example при отсутствии .env, применит миграции и заполнит SQLite.
3. Запустите **start.bat**. После готовности сервера откроется http://127.0.0.1:8000/. Оставьте консоль открытой. Остановка — Ctrl+C. Последующие запуски работают офлайн. Для WebGL используйте актуальный Chrome или Edge с аппаратным ускорением.

|Логин|Пароль|Роль|
|---|---|---|
|student1|DemoStudent1!|Murad Əliyev · студент|
|student2|DemoStudent2!|Leyla Məmmədova · студент|
|staff1|DemoStaff1!|Elvin Hüseynov · сотрудник|

Быстрый вход — кнопки под формой. Выход — значок справа вверху. Это учебный режим. Не открывайте сервер в сеть. Для отключения демо установите DEMO_MODE=0 в .env и перезапустите сервер. Демо-аккаунты будут заблокированы, в том числе для старых сессий. Секрет создаётся локально в .localkey, можно задать SECRET_KEY в окружении. По умолчанию DEBUG=0. В режиме демонстрации Django отдаёт файлы из static. Вне деморежима настройте раздачу статических файлов отдельно.

## Ручная установка и проверки в cmd.exe

Из каталога с manage.py, при первой установке:

```bat
py -3 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install -r requirements.txt
if not exist .env copy .env.example .env
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 127.0.0.1:8000
```

Для проверки или восстановления после демонстрации остановите сервер. Откройте cmd.exe в той же папке.

```bat
call .venv\Scripts\activate.bat
python manage.py check
python manage.py makemigrations --check
python manage.py test
python manage.py reset_demo
```

seed_demo повторно не добавляет исходные заявки. reset_demo удаляет созданные демо-пользователями заявки без участия реальных пользователей, восстанавливает пароли и 12 исходных примеров. Справочники переиспользуются, номера CF продолжают последовательность. Команда не очищает всю базу. Проектор в 204 свободен. Тесты используют отдельную БД.

[Сценарий защиты](docs/demo_script.md) · [Архитектура](docs/architecture.md) · [Инженерия ПО](docs/software_engineering.md) · [Проверки](docs/test_cases.md)
