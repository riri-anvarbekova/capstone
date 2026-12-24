class AvatarResponse(BaseModel):
    id: str
    name: str
    description: str
    style: str
    language: list[str]
    image_url: str