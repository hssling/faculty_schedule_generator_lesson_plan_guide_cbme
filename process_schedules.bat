@ECHO OFF
REM CBME Faculty Schedule Production Processor - Windows Batch Script
REM Run this script to process uploaded schedule files and generate CBME materials

ECHO ====================================
ECHO Faculty Schedule CBME Generator
ECHO Production Processing Script
ECHO ====================================

REM Check if virtual environment exists
IF NOT EXIST "%~dp0venv\Scripts\python.exe" (
    ECHO ERROR: Virtual environment not found!
    ECHO Please run: python -m venv venv
    ECHO Then: venv\Scripts\pip install -r requirements.txt
    PAUSE
    EXIT /B 1
)

REM Run the production processor
ECHO Processing schedule files...
"%~dp0venv\Scripts\python.exe" "%~dp0production_processor.py" --uploads "%~dp0uploads" --output "%~dp0output" --archive

REM Check if processing was successful
IF %ERRORLEVEL% EQU 0 (
    ECHO.
    ECHO ====================================
    ECHO SUCCESS: CBME Materials Generated!
    ECHO ====================================
    ECHO Check the 'output' folder for results
    ECHO.
) ELSE (
    ECHO.
    ECHO ====================================
    ECHO ERROR: Processing Failed!
    ECHO ====================================
    ECHO Check the logs for details
    ECHO.
)

ECHO Press any key to continue...
PAUSE > NUL
