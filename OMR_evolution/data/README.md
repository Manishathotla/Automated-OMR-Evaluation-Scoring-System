# Sample Data

This directory contains sample data for testing the OMR Evaluation System.

## Files

- `sample_answer_key.json` - Sample answer key for a 100-question exam (20 questions per subject)
- `sample_omr_sheet.jpg` - Sample OMR sheet image (to be added)
- `test_results.json` - Sample processed results (to be added)

## Usage

1. Use the sample answer key to configure exams
2. Test the system with sample OMR sheet images
3. Compare results with expected outputs

## Answer Key Format

The answer key follows this structure:
```json
{
  "Python": ["A", "B", "C", "D", ...],
  "Data Analysis": ["A", "B", "C", "D", ...],
  "MySQL": ["A", "B", "C", "D", ...],
  "Power BI": ["A", "B", "C", "D", ...],
  "Adv STATS": ["A", "B", "C", "D", ...]
}
```

Each subject contains exactly 15 answers (A, B, C, or D).
