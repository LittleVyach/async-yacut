from http import HTTPStatus

from flask import jsonify, request

from . import app
from .error_handlers import InvalidAPIUsage
from .links import create_url_map, get_short_url_obj


@app.route('/api/id/', methods=('POST',))
def add_url():
    request_data = request.get_json(silent=True)
    if not request_data:
        raise InvalidAPIUsage(
            'Отсутствует тело запроса', status_code=HTTPStatus.BAD_REQUEST
        )

    if 'url' not in request_data or not request_data['url']:
        raise InvalidAPIUsage('"url" является обязательным полем!')

    custom_id = request_data.get('custom_id')
    if isinstance(custom_id, str):
        custom_id = custom_id.strip() or None

    try:
        url_map = create_url_map(
            original=request_data['url'],
            short=custom_id,
            validate=True
        )
    except ValueError as error:
        raise InvalidAPIUsage(str(error))

    return jsonify(url_map.to_dict()), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=('GET',))
def get_url(short_id):
    url_map = get_short_url_obj(short_id)
    if url_map is None:
        raise InvalidAPIUsage(
            'Указанный id не найден', status_code=HTTPStatus.NOT_FOUND
        )

    return jsonify({'url': url_map.original}), HTTPStatus.OK