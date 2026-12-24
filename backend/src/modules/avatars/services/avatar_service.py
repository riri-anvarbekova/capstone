from backend.src.modules.avatars.repositories.avatar_repository import (
    get_all_avatars,
    get_avatar_by_id,
)

def get_avatar_catalog():
    return get_all_avatars()

def find_avatar(avatar_id: int):
    return get_avatar_by_id(avatar_id)

