#!/usr/bin/env python3
"""
Simple test server to verify CORS and file upload functionality
"""

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn

app = FastAPI(title="OMR Test Server")

# CORS middleware - allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "OMR Test Server is running!", "status": "ok"}

@app.get("/health")
async def health():
    return {"status": "healthy", "message": "Server is working"}

@app.get("/test")
async def test():
    return {"message": "Test endpoint working!", "cors": "enabled"}

@app.post("/upload-test")
async def upload_test(files: list[UploadFile] = File(...)):
    """Test file upload endpoint"""
    try:
        results = []
        for file in files:
            # Just read the file to test upload
            content = await file.read()
            results.append({
                "filename": file.filename,
                "size": len(content),
                "content_type": file.content_type,
                "status": "received"
            })
        
        return {
            "message": "Files received successfully!",
            "processed": len(results),
            "files": results
        }
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e), "message": "Upload failed"}
        )

if __name__ == "__main__":
    print("🚀 Starting OMR Test Server...")
    print("📍 Server will be available at: http://localhost:8000")
    print("🔧 CORS enabled for all origins")
    print("📁 Test upload endpoint: /upload-test")
    print("Press Ctrl+C to stop")
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
