from flask_wtf import FlaskForm
from wtforms import MultipleFileField, StringField, SubmitField, URLField
from wtforms.validators import DataRequired, Length, Optional, Regexp, URL

from .models import MAX_CUSTOM_ID_LENGTH


class URLForm(FlaskForm):
    """Форма создания короткой ссылки в веб-интерфейсе."""

    original_link = URLField(
        'Длинная ссылка',
        validators=[
            DataRequired(message='Обязательное поле'),
            URL(message='Некорректный URL')
        ]
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Length(
                max=MAX_CUSTOM_ID_LENGTH,
                message=(
                    f'длина ссылки не должна превышать '
                    f'{MAX_CUSTOM_ID_LENGTH} символов'
                )
            ),
            Regexp(
                r'^[a-zA-Z0-9]*$',
                message='Допустимы только латинские буквы и цифры'
            ),
            Optional()
        ]
    )
    submit = SubmitField('Создать')


class FileForm(FlaskForm):
    """Форма загрузки одного или нескольких файлов."""

    files = MultipleFileField(
        'Выберите файлы',
        validators=[
            DataRequired(message='Выберите хотя бы один файл')
        ]
    )
    submit = SubmitField('Загрузить')