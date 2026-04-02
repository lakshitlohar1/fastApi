from datetime import datetime, timedelta, timezone

from sqlalchemy import Column, DateTime, ForeignKey, Integer
from sqlalchemy.orm import declared_attr

# India Standard Time (no DST); avoids ZoneInfo/tzdata on minimal Windows installs.
IST = timezone(timedelta(hours=5, minutes=30))


def now_ist() -> datetime:
    return datetime.now(IST)


class AuditMixin:
    """status, actor refs, and timezone-aware timestamps (Asia/Kolkata / IST)."""

    status = Column(Integer, nullable=False, default=1, index=True)

    @declared_attr
    def created_by(cls):
        tab = cls.__tablename__
        return Column(
            Integer,
            ForeignKey(
                "users.id",
                ondelete="SET NULL",
                use_alter=True,
                name=f"fk_{tab}_created_by_user",
            ),
            nullable=True,
            index=True,
        )

    @declared_attr
    def updated_by(cls):
        tab = cls.__tablename__
        return Column(
            Integer,
            ForeignKey(
                "users.id",
                ondelete="SET NULL",
                use_alter=True,
                name=f"fk_{tab}_updated_by_user",
            ),
            nullable=True,
            index=True,
        )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=now_ist,
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=now_ist,
        onupdate=now_ist,
    )
