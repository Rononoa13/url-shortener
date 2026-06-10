from fastapi import FastAPI, Depends, HTTPException

from models.url import URL
from schemas.url import URLCreate, URLResponse
from db import SessionLocal, Base, engine
from services.shortener import encode

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/shorten/", response_model=URLResponse)
def create_short_url(payload: URLCreate, db=Depends(get_db)):
    # Implementation for shortening URL
    url = URL(original_url=payload.original_url, short_code="temp")
    db.add(url)
    db.commit()
    db.refresh(url)

    short_code = encode(url.id)
    url.short_code = short_code
    db.commit()
    db.refresh(url)

    return url

@app.get("/{short_code}")
def redirect_to_original(short_code: str, db=Depends(get_db)):
    url = db.query(URL).filter(URL.short_code == short_code).first()
    if not url:
        raise HTTPException(status_code=404, detail="URL not found")
    return {"original_url": url.original_url}