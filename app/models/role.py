from sqlalchemy import Column, Integer, String, Index
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.mixins import AuditMixin


class Role(Base, AuditMixin):
    __tablename__ = "roles"
    __table_args__ = (Index("ix_roles_created_at", "created_at"),)

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False, index=True)

    users_with_role = relationship(
        "User",
        back_populates="role",
        foreign_keys="User.role_id",
    )
    user_assignments = relationship(
        "UserHasRole",
        back_populates="role",
        foreign_keys="UserHasRole.role_id",
        cascade="all, delete-orphan",
    )
