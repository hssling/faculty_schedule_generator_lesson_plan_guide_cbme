# Faculty Schedule CBME Generator 🌟

[![CI/CD Pipeline](https://github.com/hssling/faculty_schedule_generator_lesson_plan_guide_cbme/actions/workflows/ci.yml/badge.svg)](https://github.com/hssling/faculty_schedule_generator_lesson_plan_guide_cbme/actions)
[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![CBME Ready](https://img.shields.io/badge/CBME-Medical%20Education-orange)](https://www.caame.ca/)
[![OCR Powered](https://img.shields.io/badge/OCR-Tesseract-green.svg)](https://github.com/tesseract-ocr/tesseract)

## CBME Production System for Faculty Scheduling and Materials Generation

An innovative automated system that leverages Optical Character Recognition (OCR) to extract faculty schedules from uploaded images (JPG/PNG) and CSV files, then generates comprehensive CBME (Competency-Based Medical Education) teaching materials including SLOs, TLMs, lesson plans, handouts, and assessment methods.

## ✨ Key Features

- 🔍 **Advanced OCR Processing**: Tesseract-powered extraction from JPG/PNG schedule images
- 🏥 **Smart Data Parsing**: Intelligent faculty name, topic, and session recognition
- 📊 **Automated Excel Generation**: Faculty-organized spreadsheets with CBME formatting
- 📚 **Complete Lesson Plans**: CBME-compliant teaching materials generation
- 🌐 **Web Interface**: User-friendly Flask application with drag-and-drop upload
- ⚡ **Batch Processing**: Handles multiple files simultaneously
- 🎯 **CBME Compliant**: Designed for medical education accreditation

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Tesseract OCR (Windows/Mac/Linux compatible)

### Installation

1. **Clone Repository**:
   ```bash
   git clone https://github.com/hssling/faculty_schedule_generator_lesson_plan_guide_cbme.git
   cd faculty_schedule_generator_lesson_plan_guide_cbme
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Tesseract OCR**:
   ```bash
   # Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
   # macOS: brew install tesseract
   # Linux: sudo apt-get install tesseract-ocr
   ```

### Usage

1. **Place Schedule Files** in the `uploads/` folder (JPG/PNG images or CSV files)

2. **Run Batch Processing**:
   ```bash
   python production_processor.py
   ```

3. **Start Web Interface** (Optional):
   ```bash
   python run.py
   # Visit http://localhost:5000
   ```

4. **Check Generated Materials** in the `output/` directory

## 📁 Project Structure

```
faculty-schedule-generator/
├── 🔧 app/                    # Flask web application
│   ├── __init__.py           # Application factory
│   ├── routes.py             # Web routes and API endpoints
│   └── processor.py          # CBME schedule processing engine
├── 📂 uploads/               # Place schedule files here
├── 📊 output/                # Generated CBME materials
├── 🎨 templates/             # Flask HTML templates
├── 🔧 production_processor.py # Batch processing script
├── 🌐 run.py                 # Web application launcher
├── 🔧 requirements.txt        # Python dependencies
├── 📖 README.md              # Project documentation
├── 🔧 pyrightconfig.json     # Python type checking
├── 🚀 .gitignore             # Git ignore patterns
└── 🔧 .github/
    └── workflows/
        └── ci.yml            # GitHub Actions CI/CD
```

## 🎯 Features

### ✅ Schedule Processing
- **Multi-format Support**: PDF and image files (JPG/PNG)
- **OCR Integration**: Automatic text extraction (requires Tesseract)
- **Faculty-wise Organization**: Creates separate sheets/materials per faculty member
- **Date/Time Tracking**: Maintains schedule integrity

### ✅ CBME Materials Generation
- **SLOs (Student Learning Objectives)**: Topic-specific learning objectives
- **TLMs (Teaching Learning Methods)**: Appropriate pedagogical methods
- **Lesson Plans**: Complete structured lesson plans per faculty
- **Handouts**: Student-ready session materials
- **Assessment Methods**: CBME-compliant evaluation strategies

### ✅ Production Workflow
- **Batch Processing**: Handles multiple files simultaneously
- **Automated Generation**: One-command CBME materials production
- **Organized Output**: Structured folders with all materials
- **Logging**: Complete processing audit trail

## 🔧 Setup Instructions

### Prerequisites
```bash
pip install -r requirements.txt
```

### REQUIRED: Install Tesseract OCR (for JPG text extraction)
**Without Tesseract installed, the system will use mock/demo data for demonstration.**

#### Windows Installation:
1. Download Tesseract from: https://github.com/UB-Mannheim/tesseract/releases/download/v5.4.0/tesseract-ocr-w64-setup-v5.4.0.20240606.exe
2. Run the installer as Administrator
3. Install to default location: `C:\Program Files\Tesseract-OCR`
4. Add to PATH: `C:\Program Files\Tesseract-OCR`
5. Test installation: `tesseract --version`

#### Or run the included installer script:
```cmd
install_tesseract.bat
```

#### Linux/Mac Installation:
```bash
# Ubuntu/Debian
sudo apt-get install tesseract-ocr

# CentOS/RHEL
sudo yum install tesseract

# macOS
brew install tesseract
```

### Configuration
- Update `.env` for production settings
- Modify `config.py` for custom file restrictions

## 💻 Usage Modes

### 1. Web Interface
```bash
python run.py
```
Opens browser interface at http://localhost:5000

### 2. Batch Production Processing
```bash
# Process all files in uploads folder
python production_processor.py

# Custom directories
python production_processor.py --uploads your_uploads_folder --output custom_output
```

### 3. API Integration
```python
from app.processor import ScheduleProcessor

processor = ScheduleProcessor()
rows = processor.process_file("schedule.pdf")
materials = processor.generate_cbme_materials(rows, "output_folder")
```

## 📊 CBME Competencies Supported

| Session Type | Competency | Example Methods |
|-------------|------------|-----------------|
| SGD | Sensory and Motor Skills | Demonstration, OSCE |
| SGT | Surgical & Technical Skills | Clinical Skills Lab, Role Play |
| FAP | Foundation of Clinical Practice | Case Study, Small Group Teaching |
| PANDEMIC | Emergency & Critical Care | Simulation, Crisis Management |
| SDL | Self-Directed Learning | Discussion, Reflective Portfolio |
| L | Laboratory Skills | Laboratory Work, Practical Assessment |

## 📈 Sample Output Structure

```
output/cbme_production_YYYYMMDD_HHMMSS/
├── excel_reports/
│   ├── CBME_Faculty_Materials.xlsx      # Comprehensive Excel with all data
│   └── Faculty-specific sheets with SLO/TLM/Assessment details
├── lesson_plans/
│   └── Lesson_Plans_Dr_Faculty_Name.txt # Detailed lesson plans
├── handouts/
│   └── Handouts_Dr_Faculty_Name.txt     # Session handouts
├── materials/                           # Archive of all generated materials
├── processing_log.txt                   # Complete audit trail
└── production_summary.json             # Processing statistics
```

## 🔄 Production Workflow

1. **Upload Phase**: Place schedule files in `uploads/` folder
2. **Processing Phase**: Run production processor to extract data
3. **Generation Phase**: Auto-generate CBME materials per faculty
4. **Output Phase**: Organized materials ready for distribution
5. **Archive Phase**: Optional cleanup and file archiving

## 🤖 Automation

### Windows Task Scheduler
Create a task to run daily/weekly:
```cmd
python C:\path\to\faculty-schedule-generator\production_processor.py --archive
```

### Cron Job (Linux/Mac)
```bash
# Daily at 6 AM
0 6 * * * cd /path/to/faculty-schedule-generator && python production_processor.py --archive
```

## 📈 Processing Statistics

The system tracks:
- Files processed
- Topics extracted
- Faculty members identified
- CBME materials generated
- Processing time and success rates

## 🔍 Troubleshooting

### Common Issues

1. **"Tesseract not found"**:
   - Install Tesseract OCR or system will use fallback mock data for demonstration
   - System is designed to work with mock data for testing

2. **"No data extracted"**:
   - Check file format (should be readable images or PDFs with tables)
   - For images: Ensure text is clear and well-contrasted

3. **"Directory not found"**:
   - Ensure proper folder structure exists
   - Run from project root directory

### Logs and Debugging
- Check `processing_log.txt` for detailed processing information
- Review `production_summary.json` for processing statistics
- Enable debug logging in `config.py` for additional output

## 📋 Requirements

- Python 3.8+
- Flask 2.3+
- pandas/openpyxl for Excel generation
- pdfplumber for PDF processing
- pytesseract + PIL for OCR
- 2GB+ RAM recommended for large batches

## ⚠️ Important Notes

- **Backup Data**: Always backup original schedule files
- **Test First**: Run with sample data before production use
- **Tesseract**: Required for image processing; system uses fallback demo data if not available
- **File Limits**: Check `config.py` for upload size restrictions
- **Production Ready**: Designed for institutional deployment

## 🤝 Contributing

This is a production-ready CBME scheduling system. For enhancements or modifications:
1. Fork the repository
2. Create feature branches for new competencies or methods
3. Test with real medical education data
4. Submit pull requests with comprehensive testing

## 📞 Support

For CBME system customization or deployment assistance, the system is designed to be extensible and production-ready for medical education institutions.
