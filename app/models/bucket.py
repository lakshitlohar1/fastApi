from sqlalchemy import Column, Integer, String, Text, Index
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.mixins import AuditMixin


class Bucket(Base, AuditMixin):
    __tablename__ = "buckets"
    __table_args__ = (Index("ix_buckets_created_at", "created_at"),)

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True)
    description = Column(Text)

    created_by_user = relationship(
        "User",
        foreign_keys="Bucket.created_by",
        viewonly=True,
    )
    updated_by_user = relationship(
        "User",
        foreign_keys="Bucket.updated_by",
        viewonly=True,
    )
