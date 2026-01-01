from fastapi import FastAPI, Depends, HTTPException, Security from fastapi.security.api_key import APIKeyHeader import uvicorn from services.video_processor import process_video_task from services.s3_service import generate_presigned_url from models.schemas import AnalysisRequest, UploadResponse

app = FastAPI(title="Staqlt AI Video Engine") API_KEY_NAME = "X-API-Key" api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=True)

async def validate_api_key(api_key: str = Security(api_key_header)): if api_key != "your_secure_base44_secret": raise HTTPException(status_code=403, detail="Invalid API Key") return api_key

@app.post("/generate-upload-url", response_model=UploadResponse) async def get_upload_url(filename: str, api_key: str = Depends(validate_api_key)): """Generates a signed URL for secure GDPR-compliant upload to EU-central-1""" return generate_presigned_url(filename)

@app.post("/process-video") async def analyze_video(request: AnalysisRequest, api_key: str = Depends(validate_api_key)): """Triggers async parallel processing of the video file""" # Background processing to ensure "no queuing visible to user" process_video_task.delay(request.s3_key, request.user_id) return {"status": "processing", "message": "Analysis started in background"}

if name == "main": uvicorn.run(app, host="0.0.0.0", port=8000)