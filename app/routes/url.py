from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from ..utils import create_unqiue_short_code

router = APIRouter()


# create short URL
@router.post("/shorten", response_model=schemas.URLResponse)
def create_shorter_url(url: schemas.URLcreate, db: Session = Depends(get_db)):
    short_code = create_unqiue_short_code(db)
    db_url = models.URL(
        original_url=str(url.original_url),
        short_code=short_code
        )

    db.add(db_url)
    db.commit()
    db.refresh(db_url)

    return db_url


# enter short url
@router.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    db_url = db.query(models.URL).filter(models.URL.short_code == short_code).first()

    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    db_url.click_count += 1
    db.commit()

    return RedirectResponse(db_url.original_url)


# statistics
@router.get("/stats/{short_code}", response_model=schemas.URLStats)
def get_stats(short_code: str, db: Session = Depends(get_db)):
    db_url = db.query(models.URL).filter(models.URL.short_code == short_code).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    return db_url
