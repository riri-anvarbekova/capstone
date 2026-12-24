
avatars = [
    {"id":1, "name": "Karina", "description":"AI assistant", "style":"Realistic", "language":["english","kazakh"],"image_url":"12345667"},
    {"id":2, "name": "Arina", "description":"Business avatar", "style":"Cartoon", "language":["russian"],"image_url":"123456678"},
    {"id":3, "name": "Rina", "description":"Personal avatar", "style":"Anime", "language":["russian","kazakh"],"image_url":"123456679"}
]


def get_avatars():
    return avatars

def get_avatar_by_id(id: int):
    for avatar in avatars:
        if avatar["id"] == id:
            return avatar

    return None