from fastapi import FastAPI, UploadFile
from google.cloud import storage
from config import PROJECT_ID, BUCKET_NAME

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/upload")
async def upload_file(file: UploadFile):
    client = storage.Client(project=PROJECT_ID)
    bucket = client.bucket(BUCKET_NAME)
    blob = bucket.blob(file.filename)

    data = await file.read()
    blob.upload_from_string(data)

    return {"message": "uploaded", "file": file.filename}
