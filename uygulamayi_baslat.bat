@echo off
cd /d "%~dp0"
echo Gerekli paketler kontrol ediliyor. Ilk seferde birkac dakika surebilir...
py -3.12 -m pip install --disable-pip-version-check -q -r requirements.txt
if errorlevel 1 (
  echo.
  echo Paketler kurulamadi. Internet baglantisini kontrol et.
  pause
  exit /b 1
)
echo Uygulama aciliyor. Kapatmak icin bu pencereyi kapat.
py -3.12 -m streamlit run uygulama.py
pause
