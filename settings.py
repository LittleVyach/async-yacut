import os


class Config(object):
    """Конфигурация приложения YaCut из переменных окружения.

    Задаёт параметры подключения к базе данных, ключ сессии Flask и токен
    доступа к Яндекс Диску. Если DATABASE_URI не указана, используется
    локальная база SQLite (db.sqlite3).
    """

    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///db.sqlite3')
    SECRET_KEY = os.getenv('SECRET_KEY')
    DISK_TOKEN = os.getenv('DISK_TOKEN')