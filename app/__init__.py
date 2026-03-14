from flask import Flask
from .config import DevelopmentConfig
from .upload_db import continents_upload, country_upload, airports_upload, passanger_upload

# Импортируем маршруты
from app.views import main
from .extensions import db
from .models import Continent, Country, Airport, Passanger

from .query import query1

def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)

    # Инициализация расширений
    db.init_app(app)
    app.app_context().push()

    #create()
    #query1()

    # создание базы данных на основе указанных в импорте моделей
    # если модели не импортированы создается пустая база данных
    with app.app_context():
        db.create_all()

    #continents_upload()
    #country_upload()
    #airports_upload() 
    #passanger_upload()

    # Регистрация Blueprint-ов
    app.register_blueprint(main)

    return app

