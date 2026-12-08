import asyncio
from flask import abort, flash, redirect, render_template, url_for

from . import app
from .forms import FileForm, URLForm
from .links import create_url_map, get_short_url_obj
from .yandex_disk import upload_files_to_disk


@app.route('/', methods=('GET', 'POST',))
def index_view():
    form = URLForm()
    if not form.validate_on_submit():
        return render_template('index.html', form=form)

    custom_id = (form.custom_id.data or '').strip() or None
    try:
        url_map = create_url_map(
            original=form.original_link.data.strip(),
            short=custom_id,
            validate=True
        )
    except ValueError as error:
        flash(str(error))
        return render_template('index.html', form=form)

    short_url = url_for(
        'redirect_view', short_id=url_map.short, _external=True
    )
    return render_template('index.html', form=form, short_url=short_url)


@app.route('/files', methods=('GET', 'POST',))
async def files_view():
    form = FileForm()
    if not form.validate_on_submit():
        return render_template('files.html', form=form)

    valid_files = [file for file in form.files.data if file and file.filename]
    if not valid_files:
        flash('Выберите хотя бы один файл')
        return render_template('files.html', form=form)

    try:
        uploaded_items = await upload_files_to_disk(valid_files)
    except Exception as error:
        flash(f'Ошибка при загрузке на Яндекс диск: {error}')
        return render_template('files.html', form=form)

    uploaded_files = []
    for item in uploaded_items:
        download_url = item.get('download_url')
        filename = item.get('filename', '')
        if not download_url:
            raise ValueError(
                f'Не удалось получить ссылку на скачивание '
                f'файла {filename}'
            )
        url_map = await asyncio.to_thread(
            create_url_map, original=download_url
        )
        short_url = url_for(
            'redirect_view', short_id=url_map.short, _external=True
        )
        uploaded_files.append({
            'filename': filename,
            'short_url': short_url,
        })
    return render_template(
        'files.html',
        form=form,
        uploaded_files=uploaded_files
    )


@app.route('/<string:short_id>')
def redirect_view(short_id):
    url_map = get_short_url_obj(short_id)
    if url_map is None:
        abort(404)
    return redirect(url_map.original)
