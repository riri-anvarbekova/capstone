from fastapi import APIRouter, HTTPException

from backend.src.modules.avatars.repositories.avatar_repository import (
    get_avatars,
    get_avatar_by_id,
)

router = APIRouter(prefix="/avatars", tags=["avatars"])

@router.get("/")
def read_avatars():
    return get_avatars()

@router.get("/{avatar_id}")
def read_avatar_by_id(avatar_id: int):
    avatar = get_avatar_by_id(avatar_id)

    if avatar is None:
        raise HTTPException(status_code=404, detail="Avatar not found")

    return avatar


