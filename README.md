# Блогикум. Часть 2: публикации

Приложение читает публикации, категории и местоположения из SQLite.
Все три модели доступны в панели администратора по адресу `/admin/`.

## Запуск в PowerShell

Выполните из корня репозитория на Python 3.12.

```powershell
py -3.12 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe .\blogicum\manage.py migrate
.\venv\Scripts\python.exe .\blogicum\manage.py loaddata db.json
.\venv\Scripts\python.exe .\blogicum\manage.py runserver 127.0.0.1:8001
```

Откройте http://127.0.0.1:8001/. Фикстура `db.json` заполняет новую
базу демонстрационными данными. Для входа в админку создайте пользователя
командой `.\venv\Scripts\python.exe .\blogicum\manage.py createsuperuser`.

## Правила показа

Главная показывает пять последних публикаций. Публикация видна, когда
она отмечена как опубликованная, её дата наступила и её категория
опубликована. На странице категории отображаются все её видимые записи.
Пустая опубликованная категория открывается, скрытая или отсутствующая
категория возвращает 404. При скрытой или отсутствующей локации в записи
отображается «Планета Земля».

## Проверка

```powershell
.\venv\Scripts\python.exe -m pytest
```
