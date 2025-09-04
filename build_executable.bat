@echo off
echo ========================================
echo  Professional Songwriting App Builder
echo ========================================
echo.

echo Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Installing PyInstaller...
pip install pyinstaller
if %errorlevel% neq 0 (
    echo ERROR: Failed to install PyInstaller
    pause
    exit /b 1
)

echo.
echo Building executable...
pyinstaller --onefile --windowed --name "SongwritingApp" songwriting_app_complete.py
if %errorlevel% neq 0 (
    echo ERROR: Failed to build executable
    pause
    exit /b 1
)

echo.
echo Creating distribution folder...
if not exist "SongwritingApp_Distribution" mkdir "SongwritingApp_Distribution"
copy "dist\SongwritingApp.exe" "SongwritingApp_Distribution\"
copy "README.md" "SongwritingApp_Distribution\"
copy "LICENSE.txt" "SongwritingApp_Distribution\"

echo.
echo ========================================
echo  BUILD COMPLETE!
echo ========================================
echo.
echo Your executable is ready in the 'SongwritingApp_Distribution' folder
echo Run SongwritingApp.exe to start the application
echo.
pause
