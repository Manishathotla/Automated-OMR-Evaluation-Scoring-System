from fastapi import FastAPI, File, UploadFile, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
import uvicorn
import os
from typing import List, Optional
import json
from datetime import datetime

from models import get_db, Exam, Student, Result
from utils import validate_image_file, save_uploaded_file
from omr_processor import OMRProcessor
from config import settings

app = FastAPI(
    title="OMR Evaluation System",
    description="Automated OMR Evaluation & Scoring System",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OMR processor
omr_processor = OMRProcessor()

@app.get("/")
async def root():
    return {"message": "OMR Evaluation System API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/test")
async def test_endpoint():
    return {"message": "Backend is working!", "timestamp": datetime.now().isoformat()}

@app.post("/upload-sheets")
async def upload_sheets(
    files: List[UploadFile] = File(...),
    exam_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """
    Upload and process multiple OMR sheets
    """
    if not files:
        raise HTTPException(status_code=400, detail="No files uploaded")
    
    results = []
    errors = []
    
    for file in files:
        try:
            # Validate file type
            if not file.content_type.startswith('image/'):
                errors.append(f"File {file.filename} is not an image")
                continue
            
            # Read file content
            content = await file.read()
            
            # Process OMR sheet
            result = await omr_processor.process_sheet(content, file.filename)
            
            # Store result in database
            db_result = Result(
                filename=file.filename,
                exam_id=exam_id,
                student_id=result.get('student_id'),
                subject_scores=json.dumps(result.get('subject_scores', {})),
                total_score=result.get('total_score', 0),
                confidence_score=result.get('confidence_score', 0),
                processing_status=result.get('status', 'completed'),
                raw_data=json.dumps(result)
            )
            db.add(db_result)
            db.commit()
            db.refresh(db_result)
            
            results.append({
                "id": db_result.id,
                "filename": file.filename,
                "result": result
            })
            
        except Exception as e:
            errors.append(f"Error processing {file.filename}: {str(e)}")
    
    return {
        "processed": len(results),
        "errors": len(errors),
        "results": results,
        "error_details": errors
    }

@app.get("/results")
async def get_results(
    exam_id: Optional[int] = None,
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """
    Get processed results with pagination
    """
    query = db.query(Result)
    
    if exam_id:
        query = query.filter(Result.exam_id == exam_id)
    
    results = query.offset(offset).limit(limit).all()
    
    return {
        "results": [
            {
                "id": r.id,
                "filename": r.filename,
                "student_id": r.student_id,
                "subject_scores": json.loads(r.subject_scores) if r.subject_scores else {},
                "total_score": r.total_score,
                "confidence_score": r.confidence_score,
                "processing_status": r.processing_status,
                "created_at": r.created_at.isoformat()
            }
            for r in results
        ],
        "total": query.count()
    }

@app.get("/results/{result_id}")
async def get_result(result_id: int, db: Session = Depends(get_db)):
    """
    Get specific result details
    """
    result = db.query(Result).filter(Result.id == result_id).first()
    
    if not result:
        raise HTTPException(status_code=404, detail="Result not found")
    
    return {
        "id": result.id,
        "filename": result.filename,
        "student_id": result.student_id,
        "subject_scores": json.loads(result.subject_scores) if result.subject_scores else {},
        "total_score": result.total_score,
        "confidence_score": result.confidence_score,
        "processing_status": result.processing_status,
        "raw_data": json.loads(result.raw_data) if result.raw_data else {},
        "created_at": result.created_at.isoformat()
    }

@app.get("/analytics")
async def get_analytics(exam_id: Optional[int] = None, db: Session = Depends(get_db)):
    """
    Get analytics and statistics
    """
    query = db.query(Result)
    
    if exam_id:
        query = query.filter(Result.exam_id == exam_id)
    
    results = query.all()
    
    if not results:
        return {"message": "No results found"}
    
    # Calculate statistics
    total_sheets = len(results)
    avg_score = sum(r.total_score for r in results) / total_sheets
    max_score = max(r.total_score for r in results)
    min_score = min(r.total_score for r in results)
    
    # Subject-wise statistics
    subject_stats = {}
    for result in results:
        if result.subject_scores:
            scores = json.loads(result.subject_scores)
            for subject, score in scores.items():
                if subject not in subject_stats:
                    subject_stats[subject] = []
                subject_stats[subject].append(score)
    
    # Calculate subject averages
    subject_averages = {
        subject: sum(scores) / len(scores)
        for subject, scores in subject_stats.items()
    }
    
    return {
        "total_sheets": total_sheets,
        "average_score": round(avg_score, 2),
        "max_score": max_score,
        "min_score": min_score,
        "subject_averages": subject_averages,
        "score_distribution": {
            "0-20": len([r for r in results if 0 <= r.total_score <= 20]),
            "21-40": len([r for r in results if 21 <= r.total_score <= 40]),
            "41-60": len([r for r in results if 41 <= r.total_score <= 60]),
            "61-80": len([r for r in results if 81 <= r.total_score <= 80]),
            "81-100": len([r for r in results if 81 <= r.total_score <= 100])
        }
    }

@app.post("/exams")
async def create_exam(
    name: str,
    description: Optional[str] = None,
    answer_key: dict = None,
    db: Session = Depends(get_db)
):
    """
    Create a new exam
    """
    exam = Exam(
        name=name,
        description=description,
        answer_key=json.dumps(answer_key) if answer_key else None
    )
    db.add(exam)
    db.commit()
    db.refresh(exam)
    
    return {
        "id": exam.id,
        "name": exam.name,
        "description": exam.description,
        "created_at": exam.created_at.isoformat()
    }

@app.get("/exams")
async def get_exams(db: Session = Depends(get_db)):
    """
    Get all exams
    """
    exams = db.query(Exam).all()
    
    return [
        {
            "id": exam.id,
            "name": exam.name,
            "description": exam.description,
            "created_at": exam.created_at.isoformat()
        }
        for exam in exams
    ]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
