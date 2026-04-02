from sqlalchemy import Column, ForeignKey, Integer, UniqueConstraint, Index
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.mixins import AuditMixin


class UserHasRole(Base, AuditMixin):
    __tablename__ = "user_has_role"
    __table_args__ = (
        UniqueConstraint("user_id", "role_id", name="uq_user_has_role_user_role"),
        Index("ix_user_has_role_created_at", "created_at"),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    role_id = Column(
        Integer,
        ForeignKey("roles.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    user = relationship(
        "User",
        back_populates="assignments",
        foreign_keys=[user_id],
    )
    role = relationship(
        "Role",
        back_populates="user_assignments",
        foreign_keys=[role_id],
    )
