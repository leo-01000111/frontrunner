from fastapi import APIRouter

router = APIRouter()


@router.post("/login")
def login():
    return {"msg": "todo"}


@router.post("/register")
def register():
    return {"msg": "todo"}
