import cv2
import numpy as np
from typing import Dict, List, Tuple, Optional
import json
from scipy import ndimage
from sklearn.cluster import KMeans
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OMRProcessor:
    def __init__(self):
        self.subjects = ["Python", "Data Analysis", "MySQL", "Power BI", "Adv STATS"]
        self.questions_per_subject = 20
        self.total_questions = 100
        
        # Default answer key (can be overridden)
        self.answer_key = {
            "Python": ["A", "B", "C", "D"] * 5,  # Placeholder
            "Data Analysis": ["A", "B", "C", "D"] * 5,
            "MySQL": ["A", "B", "C", "D"] * 5,
            "Power BI": ["A", "B", "C", "D"] * 5,
            "Adv STATS": ["A", "B", "C", "D"] * 5
        }
    
    async def process_sheet(self, image_data: bytes, filename: str) -> Dict:
        """
        Main processing function for OMR sheet
        """
        try:
            # Convert bytes to image
            nparr = np.frombuffer(image_data, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if image is None:
                raise ValueError("Could not decode image")
            
            # Preprocess image
            processed_image = self._preprocess_image(image)
            
            # Detect sheet boundaries and correct perspective
            corrected_image = self._correct_perspective(processed_image)
            
            # Detect bubble grid
            bubble_grid = self._detect_bubble_grid(corrected_image)
            
            # Extract answers
            answers = self._extract_answers(corrected_image, bubble_grid)
            
            # Calculate scores
            scores = self._calculate_scores(answers)
            
            # Calculate confidence score
            confidence = self._calculate_confidence(answers, bubble_grid)
            
            return {
                "status": "completed",
                "filename": filename,
                "student_id": self._extract_student_id(corrected_image),
                "answers": answers,
                "subject_scores": scores,
                "total_score": sum(scores.values()),
                "confidence_score": confidence,
                "processing_details": {
                    "image_shape": image.shape,
                    "bubble_count": len(bubble_grid) if bubble_grid else 0,
                    "detected_answers": len([a for a in answers.values() if a])
                }
            }
            
        except Exception as e:
            logger.error(f"Error processing sheet {filename}: {str(e)}")
            return {
                "status": "failed",
                "filename": filename,
                "error": str(e),
                "subject_scores": {},
                "total_score": 0,
                "confidence_score": 0
            }
    
    def _preprocess_image(self, image: np.ndarray) -> np.ndarray:
        """
        Preprocess image: resize, denoise, enhance contrast
        """
        # Resize if too large
        height, width = image.shape[:2]
        if width > 2000:
            scale = 2000 / width
            new_width = int(width * scale)
            new_height = int(height * scale)
            image = cv2.resize(image, (new_width, new_height))
        
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(gray)
        
        # Enhance contrast
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        enhanced = clahe.apply(denoised)
        
        return enhanced
    
    def _correct_perspective(self, image: np.ndarray) -> np.ndarray:
        """
        Detect sheet boundaries and correct perspective distortion
        """
        # Edge detection
        edges = cv2.Canny(image, 50, 150)
        
        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Find the largest rectangular contour (likely the sheet)
        largest_contour = None
        max_area = 0
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > max_area:
                # Approximate contour to polygon
                epsilon = 0.02 * cv2.arcLength(contour, True)
                approx = cv2.approxPolyDP(contour, epsilon, True)
                
                # Check if it's roughly rectangular (4 corners)
                if len(approx) == 4:
                    largest_contour = approx
                    max_area = area
        
        if largest_contour is not None:
            # Order points: top-left, top-right, bottom-right, bottom-left
            ordered_points = self._order_points(largest_contour.reshape(4, 2))
            
            # Define destination points for perspective correction
            width = 800
            height = 1000
            dst_points = np.array([
                [0, 0],
                [width, 0],
                [width, height],
                [0, height]
            ], dtype=np.float32)
            
            # Apply perspective transformation
            matrix = cv2.getPerspectiveTransform(ordered_points.astype(np.float32), dst_points)
            corrected = cv2.warpPerspective(image, matrix, (width, height))
            
            return corrected
        
        return image
    
    def _order_points(self, pts: np.ndarray) -> np.ndarray:
        """
        Order points in the format: top-left, top-right, bottom-right, bottom-left
        """
        rect = np.zeros((4, 2), dtype=np.float32)
        
        # Sum and difference of coordinates
        s = pts.sum(axis=1)
        diff = np.diff(pts, axis=1)
        
        # Top-left point has smallest sum
        rect[0] = pts[np.argmin(s)]
        # Bottom-right point has largest sum
        rect[2] = pts[np.argmax(s)]
        
        # Top-right point has smallest difference
        rect[1] = pts[np.argmin(diff)]
        # Bottom-left point has largest difference
        rect[3] = pts[np.argmax(diff)]
        
        return rect
    
    def _detect_bubble_grid(self, image: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """
        Detect bubble grid positions
        """
        # Adaptive thresholding
        thresh = cv2.adaptiveThreshold(
            image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2
        )
        
        # Find contours
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        bubbles = []
        for contour in contours:
            # Filter by area (bubbles should be roughly circular and similar size)
            area = cv2.contourArea(contour)
            if 50 < area < 500:  # Adjust these values based on your bubble size
                # Get bounding rectangle
                x, y, w, h = cv2.boundingRect(contour)
                
                # Check aspect ratio (should be roughly square)
                aspect_ratio = w / h
                if 0.7 < aspect_ratio < 1.3:
                    bubbles.append((x, y, w, h))
        
        # Sort bubbles by position (top to bottom, left to right)
        bubbles.sort(key=lambda b: (b[1] // 50, b[0] // 50))  # Group by approximate rows/columns
        
        return bubbles
    
    def _extract_answers(self, image: np.ndarray, bubble_grid: List[Tuple[int, int, int, int]]) -> Dict:
        """
        Extract answers from detected bubbles
        """
        answers = {}
        
        # Group bubbles by question (assuming 4 options per question)
        questions = {}
        for i, (x, y, w, h) in enumerate(bubble_grid):
            question_num = i // 4
            option = i % 4
            
            if question_num not in questions:
                questions[question_num] = {}
            
            # Extract bubble region
            bubble_roi = image[y:y+h, x:x+w]
            
            # Calculate fill percentage
            fill_percentage = self._calculate_fill_percentage(bubble_roi)
            
            questions[question_num][option] = fill_percentage
        
        # Determine answers based on fill percentage
        for question_num, options in questions.items():
            if question_num < self.total_questions:
                # Find the most filled option
                max_fill = max(options.values())
                if max_fill > 0.3:  # Threshold for considering a bubble filled
                    answer_option = max(options, key=options.get)
                    answers[f"Q{question_num + 1}"] = chr(65 + answer_option)  # A, B, C, D
        
        return answers
    
    def _calculate_fill_percentage(self, bubble_roi: np.ndarray) -> float:
        """
        Calculate the percentage of a bubble that is filled
        """
        # Convert to binary
        _, binary = cv2.threshold(bubble_roi, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Count filled pixels
        filled_pixels = np.sum(binary == 0)  # Black pixels (filled)
        total_pixels = binary.size
        
        return filled_pixels / total_pixels if total_pixels > 0 else 0
    
    def _calculate_scores(self, answers: Dict) -> Dict[str, int]:
        """
        Calculate subject-wise scores based on answer key
        """
        scores = {subject: 0 for subject in self.subjects}
        
        for question_key, student_answer in answers.items():
            if not student_answer:
                continue
                
            # Extract question number
            question_num = int(question_key[1:]) - 1
            
            # Determine subject
            subject_index = question_num // self.questions_per_subject
            if subject_index < len(self.subjects):
                subject = self.subjects[subject_index]
                
                # Get correct answer from answer key
                subject_questions = question_num % self.questions_per_subject
                if subject_questions < len(self.answer_key[subject]):
                    correct_answer = self.answer_key[subject][subject_questions]
                    
                    # Check if answer is correct
                    if student_answer == correct_answer:
                        scores[subject] += 1
        
        return scores
    
    def _calculate_confidence(self, answers: Dict, bubble_grid: List) -> float:
        """
        Calculate confidence score based on detection quality
        """
        if not bubble_grid:
            return 0.0
        
        # Base confidence on number of detected answers vs expected
        detected_answers = len([a for a in answers.values() if a])
        expected_answers = self.total_questions
        
        # Normalize to 0-1 scale
        confidence = min(detected_answers / expected_answers, 1.0)
        
        return round(confidence, 3)
    
    def _extract_student_id(self, image: np.ndarray) -> Optional[str]:
        """
        Extract student ID from the sheet (placeholder implementation)
        """
        # This would typically involve OCR or specific ID field detection
        # For now, return a placeholder
        return "STU001"
    
    def set_answer_key(self, answer_key: Dict[str, List[str]]):
        """
        Set the answer key for evaluation
        """
        self.answer_key = answer_key
