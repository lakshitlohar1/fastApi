from pydantic import BaseModel

class BucketCreate(BaseModel):
    name: str
    description: str
    status: int
