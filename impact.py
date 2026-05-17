from fastapi import APIRouter

router = APIRouter(prefix="/impact")

@router.post("/")
def impact(service: str):
    return {
        "service": service,
        "risk": "High",
        "affected_services": [
            "Database",
            "Notification Service"
        ]
    }
