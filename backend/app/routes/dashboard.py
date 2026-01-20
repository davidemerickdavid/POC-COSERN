from fastapi import APIRouter

router = APIRouter()

@router.get("/dashboard/resumo")
def resumo():
    return {
        "pontos": 1200,
        "lampadas": 3450,
        "municipios": 8
    }
