#!/usr/bin/env python3
"""
Create a simple test OMR sheet for testing the system
"""

import cv2
import numpy as np
import os

def create_test_omr_sheet():
    """Create a simple test OMR sheet"""
    
    # Create a white canvas
    width, height = 800, 1000
    img = np.ones((height, width, 3), dtype=np.uint8) * 255
    
    # Add title
    cv2.putText(img, "OMR TEST SHEET", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 2)
    cv2.putText(img, "Student ID: STU001", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Create bubble grid (5 subjects x 20 questions each)
    subjects = ["Python", "Data Analysis", "MySQL", "Power BI", "Adv STATS"]
    questions_per_subject = 20
    
    y_start = 150
    x_start = 100
    bubble_size = 20
    bubble_spacing = 30
    row_spacing = 40
    
    for subject_idx, subject in enumerate(subjects):
        # Subject header
        y_pos = y_start + subject_idx * (questions_per_subject * row_spacing + 50)
        cv2.putText(img, f"{subject}:", (x_start, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
        
        # Create bubbles for this subject
        for q in range(questions_per_subject):
            y_pos = y_start + subject_idx * (questions_per_subject * row_spacing + 50) + (q + 1) * row_spacing
            
            # Question number
            cv2.putText(img, f"Q{q+1:02d}:", (x_start, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            
            # Create 4 bubbles (A, B, C, D)
            for option in range(4):
                x_pos = x_start + 80 + option * bubble_spacing
                
                # Draw empty bubble
                cv2.circle(img, (x_pos, y_pos - 5), bubble_size//2, (0, 0, 0), 2)
                
                # Add option label
                cv2.putText(img, chr(65 + option), (x_pos - 5, y_pos + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
                
                # Randomly fill some bubbles (simulate student answers)
                if np.random.random() < 0.3:  # 30% chance to fill
                    cv2.circle(img, (x_pos, y_pos - 5), bubble_size//2 - 3, (0, 0, 0), -1)
    
    # Add some instructions
    cv2.putText(img, "Instructions:", (50, height - 100), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
    cv2.putText(img, "1. Fill the bubble completely with black ink", (50, height - 70), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(img, "2. Only one answer per question", (50, height - 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(img, "3. Do not make any stray marks", (50, height - 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    
    return img

def main():
    """Generate test OMR sheets"""
    
    # Create test directory
    os.makedirs("test_sheets", exist_ok=True)
    
    # Generate multiple test sheets
    for i in range(5):
        print(f"Creating test sheet {i+1}...")
        
        # Create the OMR sheet
        omr_sheet = create_test_omr_sheet()
        
        # Add some noise to make it more realistic
        noise = np.random.randint(0, 50, omr_sheet.shape, dtype=np.uint8)
        omr_sheet = cv2.add(omr_sheet, noise)
        
        # Add some rotation (slight)
        angle = np.random.uniform(-2, 2)
        center = (omr_sheet.shape[1] // 2, omr_sheet.shape[0] // 2)
        rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        omr_sheet = cv2.warpAffine(omr_sheet, rotation_matrix, (omr_sheet.shape[1], omr_sheet.shape[0]))
        
        # Save the image
        filename = f"test_sheets/omr_test_{i+1:03d}.jpg"
        cv2.imwrite(filename, omr_sheet)
        print(f"Saved: {filename}")
    
    print("\n✅ Test OMR sheets created successfully!")
    print("📁 Check the 'test_sheets' folder for sample images")
    print("🚀 You can now upload these to test the system!")

if __name__ == "__main__":
    main()
