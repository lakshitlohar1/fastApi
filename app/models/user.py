from sqlalchemy import Column, ForeignKey, Integer, String, Index
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.mixins import AuditMixin


class User(Base, AuditMixin):
    __tablename__ = "users"
    __table_args__ = (Index("ix_users_created_at", "created_at"),)

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    role_id = Column(
        Integer,
        ForeignKey("roles.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    role = relationship(
        "Role",
        back_populates="users_with_role",
        foreign_keys=[role_id],
    )
    assignments = relationship(
        "UserHasRole",
        back_populates="user",
        foreign_keys="UserHasRole.user_id",
        cascade="all, delete-orphan",
    )

    created_by_user = relationship(
        "User",
        remote_side="User.id",
        foreign_keys="User.created_by",
        viewonly=True,
    )
    updated_by_user = relationship(
        "User",
        remote_side="User.id",
        foreign_keys="User.updated_by",
        viewonly=True,
    )
