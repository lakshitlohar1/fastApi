from pydantic import BaseModel, ConfigDict
from datetime import datetime

class UserHasRoleCreate(BaseModel):
    user_id: int
    role_id: int
    status: int | None = None

class UserHasRoleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    role_id: int
    status: int
    created_by: int | None = None
    updated_by: int | None = None
    created_at: datetime
    updated_at: datetime