YaCut

**YaCut** — сервис укорачивания ссылок с веб-интерфейсом и REST API. Позволяет создавать короткие ссылки для длинных URL (с автоматической генерацией или собственным вариантом короткого идентификатора), переходить по ним, а также загружать файлы с получением коротких ссылок на них.

## Основные возможности
- Создание коротких ссылок через веб-форму и REST API (`POST /api/id/`).
- Поддержка пользовательских идентификаторов (латинские буквы и цифры) и автогенерация уникальных коротких ссылок.
- Перенаправление по короткой ссылке на исходный URL (`GET /<short_id>`).
- Получение оригинальной ссылки по короткому идентификатору через API (`GET /api/id/<short_id>/`).
- Множественная загрузка файлов через веб-интерфейс с генерацией коротких ссылок.

## Стек технологий
- Python 3
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-WTF / WTForms

### Как запустить проект Yacut:

Клонировать репозиторий и перейти в него в командной строке:

```
git clone 
```

```
cd yacut
```

Cоздать и активировать виртуальное окружение:

```
python3 -m venv venv
```

* Если у вас Linux/macOS

    ```
    source venv/bin/activate
    ```

* Если у вас windows

    ```
    source venv/scripts/activate
    ```

Установить зависимости из файла requirements.txt:

```
python3 -m pip install --upgrade pip
```

```
pip install -r requirements.txt
```

Создать в директории проекта файл .env с четыремя переменными окружения:

```
FLASK_APP=yacut
FLASK_ENV=development
SECRET_KEY=your_secret_key
DB=sqlite:///db.sqlite3
```

Создать базу данных и применить миграции:

```
flask db upgrade
```

Запустить проект:

```
flask run
```

## Примеры запросов к API:

# Создание короткой ссылки:
Тело запроса:
```
{
  "url": "[https://example.com/very/long/link](https://example.com/very/long/link)",
  "custom_id": "myid"
}
```
Пример ответа(201 created):
```
{
  "url": "[https://example.com/very/long/link](https://example.com/very/long/link)",
  "short_link": "[http://127.0.0.1:5000/myid](http://127.0.0.1:5000/myid)"
}
```
Получение оригинальной ссылки GET /api/id/<short_id>/:
```
{
  "url": "[https://example.com/very/long/link](https://example.com/very/long/link)"
}
```
