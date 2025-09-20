import os
import json
import hashlib
from typing import Dict, List, Any
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

def generate_file_hash(file_content: bytes) -> str:
    """Generate SHA-256 hash for file content"""
    return hashlib.sha256(file_content).hexdigest()

def save_uploaded_file(file_content: bytes, filename: str, upload_dir: str) -> str:
    """Save uploaded file and return the file path"""
    os.makedirs(upload_dir, exist_ok=True)
    
    # Generate unique filename to avoid conflicts
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    name, ext = os.path.splitext(filename)
    unique_filename = f"{name}_{timestamp}{ext}"
    
    file_path = os.path.join(upload_dir, unique_filename)
    
    with open(file_path, 'wb') as f:
        f.write(file_content)
    
    return file_path

def validate_image_file(file_content: bytes, filename: str) -> bool:
    """Validate if the uploaded file is a valid image"""
    # Check file extension
    allowed_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
    _, ext = os.path.splitext(filename.lower())
    
    if ext not in allowed_extensions:
        return False
    
    # Check file size (10MB limit)
    max_size = 10 * 1024 * 1024  # 10MB
    if len(file_content) > max_size:
        return False
    
    # Basic image header validation
    image_signatures = {
        b'\xff\xd8\xff': 'JPEG',
        b'\x89PNG\r\n\x1a\n': 'PNG',
        b'BM': 'BMP',
        b'II*\x00': 'TIFF',
        b'MM\x00*': 'TIFF'
    }
    
    for signature in image_signatures.keys():
        if file_content.startswith(signature):
            return True
    
    return False

def format_score_data(subject_scores: Dict[str, int]) -> Dict[str, Any]:
    """Format score data for API response"""
    total_score = sum(subject_scores.values())
    max_possible = len(subject_scores) * 20  # Assuming 20 questions per subject
    
    return {
        'subject_scores': subject_scores,
        'total_score': total_score,
        'max_possible': max_possible,
        'percentage': round((total_score / max_possible) * 100, 2) if max_possible > 0 else 0
    }

def calculate_confidence_score(answers: Dict, total_questions: int) -> float:
    """Calculate confidence score based on detection quality"""
    if not answers or total_questions == 0:
        return 0.0
    
    detected_answers = len([a for a in answers.values() if a])
    confidence = min(detected_answers / total_questions, 1.0)
    
    return round(confidence, 3)

def create_audit_log(action: str, details: Dict[str, Any]) -> Dict[str, Any]:
    """Create audit log entry"""
    return {
        'timestamp': datetime.now().isoformat(),
        'action': action,
        'details': details,
        'user_id': 'system'  # In a real app, this would be the actual user ID
    }

def export_results_to_csv(results: List[Dict], filename: str) -> str:
    """Export results to CSV format"""
    import csv
    
    if not results:
        return ""
    
    # Get all possible keys from all results
    all_keys = set()
    for result in results:
        all_keys.update(result.keys())
    
    # Create CSV content
    output = []
    writer = csv.DictWriter(output, fieldnames=sorted(all_keys))
    writer.writeheader()
    writer.writerows(results)
    
    return '\n'.join(output)

def export_results_to_excel(results: List[Dict], filename: str) -> bytes:
    """Export results to Excel format"""
    import pandas as pd
    from io import BytesIO
    
    if not results:
        return b''
    
    df = pd.DataFrame(results)
    
    # Create Excel file in memory
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Results', index=False)
    
    output.seek(0)
    return output.getvalue()

def validate_answer_key(answer_key: Dict[str, List[str]]) -> bool:
    """Validate answer key format"""
    required_subjects = ["Python", "Data Analysis", "MySQL", "Power BI", "Adv STATS"]
    
    # Check if all required subjects are present
    if not all(subject in answer_key for subject in required_subjects):
        return False
    
    # Check if each subject has exactly 20 answers
    for subject, answers in answer_key.items():
        if len(answers) != 20:
            return False
        
        # Check if all answers are valid (A, B, C, D)
        valid_answers = {'A', 'B', 'C', 'D'}
        if not all(answer in valid_answers for answer in answers):
            return False
    
    return True

def get_processing_stats(results: List[Dict]) -> Dict[str, Any]:
    """Calculate processing statistics"""
    if not results:
        return {
            'total': 0,
            'completed': 0,
            'failed': 0,
            'processing': 0,
            'success_rate': 0
        }
    
    total = len(results)
    completed = len([r for r in results if r.get('processing_status') == 'completed'])
    failed = len([r for r in results if r.get('processing_status') == 'failed'])
    processing = len([r for r in results if r.get('processing_status') == 'processing'])
    
    success_rate = (completed / total * 100) if total > 0 else 0
    
    return {
        'total': total,
        'completed': completed,
        'failed': failed,
        'processing': processing,
        'success_rate': round(success_rate, 2)
    }
