from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.mixins import now_ist
from app.models.userhasrole import UserHasRole
from app.schemas.userhasrole import UserHasRoleCreate, UserHasRoleResponse

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=UserHasRoleResponse)
def create_userhasrole(userhasrole: UserHasRoleCreate, db: Session = Depends(get_db)):
    existing = db.query(UserHasRole).filter(UserHasRole.user_id == userhasrole.user_id, UserHasRole.role_id == userhasrole.role_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="UserHasRole already exists")
    new_userhasrole = UserHasRole(user_id=userhasrole.user_id, role_id=userhasrole.role_id, status=1)
    db.add(new_userhasrole)
    db.commit()
    db.refresh(new_userhasrole)
    return new_userhasrole


@router.get("/", response_model=list[UserHasRoleResponse])
def get_userhasroles(db: Session = Depends(get_db)):
    return db.query(UserHasRole).filter(UserHasRole.status == 1).all()


@router.get("/{userhasrole_id}", response_model=UserHasRoleResponse)
def get_userhasrole(userhasrole_id: int, db: Session = Depends(get_db)):
    row = db.query(UserHasRole).filter(UserHasRole.id == userhasrole_id, UserHasRole.status == 1).first()
    if not row:
        raise HTTPException(status_code=404, detail="UserHasRole not found")
    return row


@router.put("/{userhasrole_id}", response_model=UserHasRoleResponse)
def update_userhasrole(userhasrole_id: int, userhasrole: UserHasRoleCreate, db: Session = Depends(get_db)):
    row = db.query(UserHasRole).filter(UserHasRole.id == userhasrole_id, UserHasRole.status == 1).first()
    if not row:
        raise HTTPException(status_code=404, detail="UserHasRole not found")
    taken = (
        db.query(UserHasRole)
        .filter(UserHasRole.user_id == userhasrole.user_id, UserHasRole.role_id == userhasrole.role_id, UserHasRole.id != userhasrole_id, UserHasRole.status == 1)
        .first()
    )
    if taken:
        raise HTTPException(status_code=400, detail="UserHasRole already exists")
    row.user_id = userhasrole.user_id
    row.role_id = userhasrole.role_id
    if userhasrole.status is not None:
        row.status = userhasrole.status
    row.updated_at = now_ist()
    db.commit()
    db.refresh(row)
    return row


@router.delete("/{userhasrole_id}")
def delete_userhasrole(userhasrole_id: int, db: Session = Depends(get_db)):
    row = db.query(UserHasRole).filter(UserHasRole.id == userhasrole_id, UserHasRole.status == 1).first()
    if not row:
        raise HTTPException(status_code=404, detail="UserHasRole not found")
    db.delete(row)
    db.commit()
    return {"message": "Deleted"}
