@ECHO OFF
REM Tesseract OCR Installer Script
REM Manual installation required for JPG text extraction

ECHO ===========================================
ECHO Tesseract OCR Installation Instructions
ECHO ===========================================
ECHO.
ECHO To enable real text extraction from JPG images,
ECHO please follow these manual installation steps:
ECHO.
ECHO 1. Download Tesseract-OCR from:
ECHO    https://github.com/UB-Mannheim/tesseract/wiki
ECHO    - Click "tesseract-ocr-w64-setup-v5.4.0.20240606.exe"
ECHO    - Or find latest version from Releases
ECHO.
ECHO 2. Run the installer as Administrator
ECHO.
ECHO 3. Install to default location (C:\Program Files\Tesseract-OCR)
ECHO.
ECHO 4. After installation, run this batch file again
ECHO    to test the installation.
ECHO.
ECHO --------------------------------------------
ECHO.
ECHO Testing current Tesseract installation...
ECHO.

REM Test if Tesseract is installed
tesseract --version >nul 2>&1
IF %ERRORLEVEL% EQU 0 (
    ECHO ✅ SUCCESS: Tesseract OCR is installed!
    ECHO    Version:
    tesseract --version
    ECHO.
    ECHO Now the system can extract real text from JPG images.
    ECHO Run: python production_processor.py
) ELSE (
    ECHO ❌ ERROR: Tesseract OCR not found or not in PATH.
    ECHO.
    ECHO Please complete the manual installation steps above.
    ECHO Then run this batch file again to test.
)
ECHO.
PAUSE
