import random
import re
import string

from . import db
from .models import MAX_CUSTOM_ID_LENGTH, URLMap

SHORT_ID_LENGTH = 6
ALLOWED_CHARS = string.ascii_letters + string.digits
SHORT_ID_REGEX = re.compile(r'^[a-zA-Z0-9]+$')
RESERVED_SHORT_IDS = {'files'}


def get_short_url_obj(short_id):
    return URLMap.query.filter_by(short=short_id).first()


def get_unique_short_id():
    while True:
        short_id = ''.join(
            random.choices(ALLOWED_CHARS, k=SHORT_ID_LENGTH)
        )
        if (
            short_id not in RESERVED_SHORT_IDS
            and not get_short_url_obj(short_id)
        ):
            return short_id


def create_url_map(original, short=None, validate=True):
    if short:
        if validate:
            if (
                len(short) > MAX_CUSTOM_ID_LENGTH
                or not SHORT_ID_REGEX.match(short)
            ):
                raise ValueError(
                    'Указано недопустимое имя для короткой ссылки'
                )
        if short in RESERVED_SHORT_IDS or get_short_url_obj(short):
            raise ValueError(
                'Предложенный вариант короткой ссылки уже существует.'
            )
    else:
        short = get_unique_short_id()

    url_map = URLMap(original=original, short=short)
    db.session.add(url_map)
    db.session.commit()
    return url_map