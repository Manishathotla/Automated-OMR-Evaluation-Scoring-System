from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    # Database settings
    database_url: str = "sqlite:///./omr_evaluation.db"
    
    # File upload settings
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    allowed_extensions: list = [".jpg", ".jpeg", ".png", ".bmp", ".tiff"]
    upload_dir: str = "uploads"
    
    # OMR processing settings
    bubble_detection_threshold: float = 0.3
    confidence_threshold: float = 0.7
    max_rotation_angle: float = 45.0
    
    # Answer key settings
    subjects: list = ["Python", "Data Analysis", "MySQL", "Power BI", "Adv STATS"]
    questions_per_subject: int = 20
    total_questions: int = 100
    
    # API settings
    api_title: str = "OMR Evaluation System"
    api_version: str = "1.0.0"
    debug: bool = True
    
    class Config:
        env_file = ".env"

# Create settings instance
settings = Settings()

# Ensure upload directory exists
os.makedirs(settings.upload_dir, exist_ok=True)
