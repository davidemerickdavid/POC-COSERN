from fastapi import APIRouter, UploadFile, File

router = APIRouter()

@router.post("/upload")
async def upload_dbf(file: UploadFile = File(...)):
    return {"status": "upload recebido", "arquivo": file.filename}
