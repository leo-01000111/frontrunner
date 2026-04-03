from fastapi import APIRouter

router = APIRouter()


@router.get("/applications")
def list_applications():
    return {"msg": "todo"}


@router.post("/applications/{application_id}/approve")
def approve_application(application_id: int):
    return {"msg": "todo"}


@router.post("/applications/{application_id}/reject")
def reject_application(application_id: int):
    return {"msg": "todo"}
