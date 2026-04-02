from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.bucket import Bucket
from app.models.mixins import now_ist
from app.schemas.bucket import BucketCreate

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_bucket(bucket: BucketCreate, db: Session = Depends(get_db)):
    new_bucket = Bucket(**bucket.dict())
    db.add(new_bucket)
    db.commit()
    db.refresh(new_bucket)
    return new_bucket

@router.get("/")
def get_buckets(db: Session = Depends(get_db)):
    return db.query(Bucket).all()

@router.put("/{id}")
def update_bucket(id: int, bucket: BucketCreate, db: Session = Depends(get_db)):
    data = db.query(Bucket).filter(Bucket.id == id).first()
    for key, value in bucket.dict().items():
        setattr(data, key, value)
    data.updated_at = now_ist()
    db.commit()
    return {"message": "Updated"}

@router.delete("/{id}")
def delete_bucket(id: int, db: Session = Depends(get_db)):
    data = db.query(Bucket).filter(Bucket.id == id).first()
    db.delete(data)
    db.commit()
    return {"message": "Deleted"}
