from fastapi import FastAPI
from app.routers import user, bucket, role

app = FastAPI()

app.include_router(user.router, prefix="/users")
app.include_router(bucket.router, prefix="/buckets")
app.include_router(role.router, prefix="/roles")
