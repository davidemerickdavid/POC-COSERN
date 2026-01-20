from fastapi import APIRouter

router = APIRouter()

@router.get("/mapa")
def mapa():
    return {"type": "FeatureCollection", "features": []}
