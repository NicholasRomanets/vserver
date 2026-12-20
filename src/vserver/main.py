from fastapi import APIRouter, FastAPI


users_router = APIRouter(prefix="/users", tags=["users"])


@users_router.get("/{user_id}")
async def get_user(user_id: int):
    return {"user_id": user_id}


app = FastAPI()
app.include_router(users_router)