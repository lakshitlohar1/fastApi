"""audit_ist_fks_indexes

Revision ID: c7e8f9a0b1c2
Revises: b94912bbd3c3
Create Date: 2026-04-02

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy import text


revision: str = "c7e8f9a0b1c2"
down_revision: Union[str, Sequence[str], None] = "b94912bbd3c3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        "buckets",
        "created_at",
        existing_type=sa.DateTime(),
        type_=sa.DateTime(timezone=True),
        existing_nullable=True,
    )
    op.alter_column(
        "buckets",
        "updated_at",
        existing_type=sa.DateTime(),
        type_=sa.DateTime(timezone=True),
        existing_nullable=True,
    )
    op.create_foreign_key(
        "fk_buckets_created_by_user",
        "buckets",
        "users",
        ["created_by"],
        ["id"],
        ondelete="SET NULL",
    )
    op.create_foreign_key(
        "fk_buckets_updated_by_user",
        "buckets",
        "users",
        ["updated_by"],
        ["id"],
        ondelete="SET NULL",
    )
    op.create_index("ix_buckets_created_at", "buckets", ["created_at"])
    op.create_index("ix_buckets_name", "buckets", ["name"])
    op.create_index("ix_buckets_status", "buckets", ["status"])

    op.add_column("users", sa.Column("status", sa.Integer(), nullable=True))
    op.add_column("users", sa.Column("created_by", sa.Integer(), nullable=True))
    op.add_column("users", sa.Column("updated_by", sa.Integer(), nullable=True))
    op.add_column("users", sa.Column("created_at", sa.DateTime(timezone=True), nullable=True))
    op.add_column("users", sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True))

    op.execute(
        text(
            "UPDATE users SET status = 1, created_at = UTC_TIMESTAMP(), "
            "updated_at = UTC_TIMESTAMP() WHERE status IS NULL"
        )
    )

    op.alter_column(
        "users",
        "status",
        existing_type=sa.Integer(),
        nullable=False,
        server_default=sa.text("1"),
    )
    op.alter_column(
        "users",
        "created_at",
        existing_type=sa.DateTime(timezone=True),
        nullable=False,
    )
    op.alter_column(
        "users",
        "updated_at",
        existing_type=sa.DateTime(timezone=True),
        nullable=False,
    )

    op.create_index("ix_users_created_at", "users", ["created_at"])
    op.create_index("ix_users_role_id", "users", ["role_id"])
    op.create_index("ix_users_status", "users", ["status"])
    op.create_index("ix_users_created_by", "users", ["created_by"])
    op.create_index("ix_users_updated_by", "users", ["updated_by"])

    op.create_foreign_key(
        "fk_users_created_by_user",
        "users",
        "users",
        ["created_by"],
        ["id"],
        ondelete="SET NULL",
    )
    op.create_foreign_key(
        "fk_users_updated_by_user",
        "users",
        "users",
        ["updated_by"],
        ["id"],
        ondelete="SET NULL",
    )

    op.add_column("roles", sa.Column("status", sa.Integer(), nullable=True))
    op.add_column("roles", sa.Column("created_by", sa.Integer(), nullable=True))
    op.add_column("roles", sa.Column("updated_by", sa.Integer(), nullable=True))
    op.add_column("roles", sa.Column("created_at", sa.DateTime(timezone=True), nullable=True))
    op.add_column("roles", sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True))

    op.execute(
        text(
            "UPDATE roles SET status = 1, created_at = UTC_TIMESTAMP(), "
            "updated_at = UTC_TIMESTAMP() WHERE status IS NULL"
        )
    )

    op.alter_column(
        "roles",
        "status",
        existing_type=sa.Integer(),
        nullable=False,
        server_default=sa.text("1"),
    )
    op.alter_column(
        "roles",
        "created_at",
        existing_type=sa.DateTime(timezone=True),
        nullable=False,
    )
    op.alter_column(
        "roles",
        "updated_at",
        existing_type=sa.DateTime(timezone=True),
        nullable=False,
    )

    op.create_index("ix_roles_created_at", "roles", ["created_at"])
    op.create_index("ix_roles_status", "roles", ["status"])
    op.create_index("ix_roles_created_by", "roles", ["created_by"])
    op.create_index("ix_roles_updated_by", "roles", ["updated_by"])

    op.create_foreign_key(
        "fk_roles_created_by_user",
        "roles",
        "users",
        ["created_by"],
        ["id"],
        ondelete="SET NULL",
    )
    op.create_foreign_key(
        "fk_roles_updated_by_user",
        "roles",
        "users",
        ["updated_by"],
        ["id"],
        ondelete="SET NULL",
    )

    op.add_column(
        "user_has_role",
        sa.Column("created_by", sa.Integer(), nullable=True),
    )
    op.add_column(
        "user_has_role",
        sa.Column("updated_by", sa.Integer(), nullable=True),
    )

    op.create_index("ix_user_has_role_created_at", "user_has_role", ["created_at"])
    op.create_index("ix_user_has_role_status", "user_has_role", ["status"])
    op.create_index("ix_user_has_role_created_by", "user_has_role", ["created_by"])
    op.create_index("ix_user_has_role_updated_by", "user_has_role", ["updated_by"])

    op.create_foreign_key(
        "fk_user_has_role_created_by_user",
        "user_has_role",
        "users",
        ["created_by"],
        ["id"],
        ondelete="SET NULL",
    )
    op.create_foreign_key(
        "fk_user_has_role_updated_by_user",
        "user_has_role",
        "users",
        ["updated_by"],
        ["id"],
        ondelete="SET NULL",
    )

    op.create_unique_constraint(
        "uq_user_has_role_user_role",
        "user_has_role",
        ["user_id", "role_id"],
    )


def downgrade() -> None:
    op.drop_constraint("uq_user_has_role_user_role", "user_has_role", type_="unique")

    op.drop_constraint("fk_user_has_role_updated_by_user", "user_has_role", type_="foreignkey")
    op.drop_constraint("fk_user_has_role_created_by_user", "user_has_role", type_="foreignkey")
    op.drop_index("ix_user_has_role_updated_by", table_name="user_has_role")
    op.drop_index("ix_user_has_role_created_by", table_name="user_has_role")
    op.drop_index("ix_user_has_role_status", table_name="user_has_role")
    op.drop_index("ix_user_has_role_created_at", table_name="user_has_role")
    op.drop_column("user_has_role", "updated_by")
    op.drop_column("user_has_role", "created_by")

    op.drop_constraint("fk_roles_updated_by_user", "roles", type_="foreignkey")
    op.drop_constraint("fk_roles_created_by_user", "roles", type_="foreignkey")
    op.drop_index("ix_roles_updated_by", table_name="roles")
    op.drop_index("ix_roles_created_by", table_name="roles")
    op.drop_index("ix_roles_status", table_name="roles")
    op.drop_index("ix_roles_created_at", table_name="roles")
    op.drop_column("roles", "updated_at")
    op.drop_column("roles", "created_at")
    op.drop_column("roles", "updated_by")
    op.drop_column("roles", "created_by")
    op.drop_column("roles", "status")

    op.drop_constraint("fk_users_updated_by_user", "users", type_="foreignkey")
    op.drop_constraint("fk_users_created_by_user", "users", type_="foreignkey")
    op.drop_index("ix_users_updated_by", table_name="users")
    op.drop_index("ix_users_created_by", table_name="users")
    op.drop_index("ix_users_status", table_name="users")
    op.drop_index("ix_users_role_id", table_name="users")
    op.drop_index("ix_users_created_at", table_name="users")
    op.drop_column("users", "updated_at")
    op.drop_column("users", "created_at")
    op.drop_column("users", "updated_by")
    op.drop_column("users", "created_by")
    op.drop_column("users", "status")

    op.drop_constraint("fk_buckets_updated_by_user", "buckets", type_="foreignkey")
    op.drop_constraint("fk_buckets_created_by_user", "buckets", type_="foreignkey")
    op.drop_index("ix_buckets_status", table_name="buckets")
    op.drop_index("ix_buckets_name", table_name="buckets")
    op.drop_index("ix_buckets_created_at", table_name="buckets")
    op.alter_column(
        "buckets",
        "updated_at",
        existing_type=sa.DateTime(timezone=True),
        type_=sa.DateTime(),
        existing_nullable=True,
    )
    op.alter_column(
        "buckets",
        "created_at",
        existing_type=sa.DateTime(timezone=True),
        type_=sa.DateTime(),
        existing_nullable=True,
    )
