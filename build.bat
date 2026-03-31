@echo off
echo 1. Installing PyInstaller...
python -m pip install pyinstaller
echo 2. Building G-Code Converter as a single executable...
python -m PyInstaller --noconfirm --onefile --windowed --name "GCode_Right_Angle_Converter" "gcode_converter.py"
echo 3. Build complete! You can find the executable in the "dist" folder.
pause
