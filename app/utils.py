import random
import string
from sqlalchemy.orm import Session
from . import models


def generate_short_code(length: int = 6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))


def create_unqiue_short_code(db: Session) -> str:
    while True:
        short_code = generate_short_code()
        exists = db.query(models.URL).filter(
            models.URL.short_code == short_code
            ).first()
        if not exists:
            return short_code
