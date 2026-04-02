from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.mixins import now_ist
from app.models.role import Role
from app.schemas.role import RoleCreate, RoleResponse

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=RoleResponse)
def create_role(role: RoleCreate, db: Session = Depends(get_db)):
    existing = db.query(Role).filter(Role.name == role.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Role name already exists")
    new_role = Role(name=role.name)
    db.add(new_role)
    db.commit()
    db.refresh(new_role)
    return new_role


@router.get("/", response_model=list[RoleResponse])
def get_roles(db: Session = Depends(get_db)):
    return db.query(Role).all()


@router.get("/{role_id}", response_model=RoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db)):
    row = db.query(Role).filter(Role.id == role_id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Role not found")
    return row


@router.put("/{role_id}", response_model=RoleResponse)
def update_role(role_id: int, role: RoleCreate, db: Session = Depends(get_db)):
    row = db.query(Role).filter(Role.id == role_id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Role not found")
    taken = (
        db.query(Role)
        .filter(Role.name == role.name, Role.id != role_id)
        .first()
    )
    if taken:
        raise HTTPException(status_code=400, detail="Role name already exists")
    row.name = role.name
    row.updated_at = now_ist()
    db.commit()
    db.refresh(row)
    return row


@router.delete("/{role_id}")
def delete_role(role_id: int, db: Session = Depends(get_db)):
    row = db.query(Role).filter(Role.id == role_id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Role not found")
    db.delete(row)
    db.commit()
    return {"message": "Deleted"}
