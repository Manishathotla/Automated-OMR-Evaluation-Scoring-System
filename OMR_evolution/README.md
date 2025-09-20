# Automated OMR Evaluation & Scoring System

A comprehensive solution for automated Optical Mark Recognition (OMR) evaluation and scoring, designed for educational institutions conducting large-scale assessments.

## Features

- 📱 **Mobile Camera Capture**: Process OMR sheets captured via mobile phone
- 🔧 **Advanced Image Processing**: Automatic rotation, skew correction, and perspective rectification
- 🎯 **Accurate Bubble Detection**: ML-enhanced bubble detection with <0.5% error tolerance
- 📊 **Multi-Version Support**: Handle 2-4 different sheet versions per exam
- 🌐 **Web Interface**: Modern, professional web application for evaluators
- 📈 **Analytics Dashboard**: Comprehensive reporting and analytics
- 📁 **Export Capabilities**: CSV/Excel export functionality
- 🔍 **Audit Trail**: Complete audit trail with image overlays

## Tech Stack

### Backend
- **Python** with FastAPI
- **OpenCV** for image processing
- **NumPy/SciPy** for mathematical operations
- **Scikit-learn** for ML classification
- **SQLAlchemy** for database operations

### Frontend
- **React** with TypeScript
- **Tailwind CSS** for styling
- **Framer Motion** for animations
- **Recharts** for data visualization
- **Lucide React** for icons

## Quick Start

### Backend Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the FastAPI server
python main.py
```

### Frontend Setup
```bash
# Install Node.js dependencies
npm install

# Start development server
npm run dev
```

## Project Structure

```
omr-evaluation-system/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── omr_processor.py        # Core OMR processing logic
│   ├── models.py              # Database models
│   ├── utils.py               # Utility functions
│   └── config.py              # Configuration settings
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/            # Page components
│   │   ├── services/         # API services
│   │   └── utils/            # Utility functions
│   └── public/               # Static assets
├── data/                     # Sample data and test images
└── docs/                     # Documentation
```

## Usage

1. **Upload OMR Sheets**: Use the web interface to upload captured OMR images
2. **Process Sheets**: The system automatically processes and evaluates each sheet
3. **Review Results**: Check the dashboard for scores and flagged sheets
4. **Export Data**: Download results in CSV or Excel format

## License

MIT License - see LICENSE file for details.
