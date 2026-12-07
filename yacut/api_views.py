from flask import jsonify, request

from . import app
from .error_handlers import InvalidAPIUsage
from .utils import create_url_map, get_short_url_obj


@app.route('/api/id/', methods=['POST'])
def add_url():
    data = request.get_json(silent=True)
    if not data:
        raise InvalidAPIUsage('Отсутствует тело запроса', status_code=400)

    if 'url' not in data or not data['url']:
        raise InvalidAPIUsage('"url" является обязательным полем!')

    custom_id = data.get('custom_id')
    if isinstance(custom_id, str):
        custom_id = custom_id.strip() or None

    try:
        url_map = create_url_map(
            original=data['url'],
            short=custom_id,
            validate=True
        )
    except ValueError as error:
        raise InvalidAPIUsage(str(error))

    return jsonify(url_map.to_dict()), 201


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_url(short_id):
    url_map = get_short_url_obj(short_id)
    if url_map is None:
        raise InvalidAPIUsage('Указанный id не найден', status_code=404)

    return jsonify({'url': url_map.original}), 200