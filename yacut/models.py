from datetime import datetime, timezone

from flask import url_for

from yacut import db

MAX_CUSTOM_ID_LENGTH = 16


def utc_now():
    """Возращает текущее время по UTC."""
    return datetime.now(timezone.utc)


class URLMap(db.Model):
    """Модель связи оригинального URL и короткого идентификатора."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String(2048), nullable=False)
    short = db.Column(
        db.String(MAX_CUSTOM_ID_LENGTH),
        unique=True,
        nullable=False
    )
    timestamp = db.Column(
        db.DateTime,
        index=True,
        default=utc_now
    )

    def to_dict(self):
        return {
            'url': self.original,
            'short_link': url_for(
                'redirect_view', short_id=self.short, _external=True
            )
        }