from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from . import schemas, models
from datetime import datetime
from typing import List

router = APIRouter(prefix="/api/developers", tags=["developers"])

@router.post("/", response_model=schemas.DeveloperResponse, status_code=status.HTTP_201_CREATED)
def create_developer(developer: schemas.DeveloperCreate, db: Session = Depends(get_db)):
  developer.validate_url()
  developer.validate_at_least_one_url()

  existing = db.query(models.Developer).filter(models.Developer.email == developer.email).first()
  if(existing):
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Developer already exists")

  db_developer = models.Developer(**developer.dict())
  db.add(db_developer)
  db.commit()
  db.refresh(db_developer)
  return db_developer

@router.get("/", response_model=List[schemas.DeveloperResponse])
def list_developers(
  skip: int = 0,
  limit: int = 100,
  email_sent: bool = None,
  db: Session = Depends(get_db)
):
  query = db.query(models.Developer)
  if email_sent is not None:
    query = query.filter(models.Developer.email_sent == email_sent)
  return query.offset(skip).limit(limit).all()

@router.get("/{developer_id}", response_model=schemas.DeveloperResponse)
def get_developer(developer_id: int, db: Session = Depends(get_db)):
  developer = db.query(models.Developer).filter(models.Developer.id == developer_id).first()
  if not developer:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Developer not found")
  return developer

@router.patch("/{developer_id}/mark-sent")
def mark_developer_email_sent(developer_id: int, db: Session = Depends(get_db)):
  developer = db.query(models.Developer).filter(models.Developer.id == developer_id).first()
  if not developer:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Developer not found")
  developer.email_sent = True
  developer.email_sent_at = datetime.now()
  db.commit()
  db.refresh(developer)
  return developer

@router.delete("/{developer_id}", response_model=schemas.DeveloperResponse)
def delete_developer(developer_id: int, db: Session = Depends(get_db)):
  developer = db.query(models.Developer).filter(models.Developer.id == developer_id).first()
  if not developer:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Developer not found")
  db.delete(developer)
  db.commit()
  print(developer, "deleted")
  return developer
