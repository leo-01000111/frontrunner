from fastapi import APIRouter

router = APIRouter()


@router.get("/f1/next-race")
def f1_next_race():
    return {"msg": "todo"}
