# PowerShell script to download and install Tesseract OCR
Write-Host "Downloading Tesseract OCR..." -ForegroundColor Green

$url = "https://github.com/UB-Mannheim/tesseract/releases/download/v5.4.0/tesseract-ocr-w64-setup-v5.4.0.20240606.exe"
$output = "$PSScriptRoot\tesseract-installer.exe"

try {
    Invoke-WebRequest -Uri $url -OutFile $output -TimeoutSec 60
    Write-Host "✅ Download completed successfully!" -ForegroundColor Green
    Write-Host "Installing Tesseract OCR..." -ForegroundColor Yellow

    # Start the installer (this may require admin privileges)
    Start-Process -FilePath $output -Wait -Verb RunAs

    Write-Host "✅ Installation completed! Please restart your command prompt." -ForegroundColor Green
    Write-Host "After restart, test with: tesseract --version" -ForegroundColor Cyan

} catch {
    Write-Host "❌ Download failed. Please download manually from:" -ForegroundColor Red
    Write-Host $url -ForegroundColor Yellow
    Write-Host "Then run the installer as Administrator." -ForegroundColor Yellow
}

Read-Host "Press Enter to continue"
