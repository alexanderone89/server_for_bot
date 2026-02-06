from fastapi import APIRouter

from .db.repository import (
    create_user,
    get_all_users,
    get_user_by_id,
    update_user,
    delete_user)
from .schemas import UserModel

router = APIRouter()

@router.post("/reg", response_model=UserModel)
async def user_reg(user: UserModel):
        return await create_user(user.name, user.email)

@router.get("/users")
async def get_users(order_by, direction):
    return await get_all_users(order_by=order_by, direction=direction)

@router.get("/users/{user_id}")
async def get_user(user_id: int):
    return await get_user_by_id(user_id)

@router.put("/users/{user_id}")
async def update_user_data(user_id: int, data: UserModel):
    return await update_user(user_id, data.name, data.email)

@router.delete("/users/{user_id}")
async def delete_user_data(user_id: int):
    return await delete_user(user_id)
