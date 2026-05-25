@echo off
REM Build script for Packet Analyzer

echo.
echo ============================================
echo   Packet Analyzer Build Script
echo ============================================
echo.

REM Try using g++ with gnu++17
echo Attempting to build with MinGW GCC...
g++ -std=gnu++17 -O2 -I include -o packet_analyzer.exe ^
    src/main.cpp ^
    src/pcap_reader.cpp ^
    src/packet_parser.cpp ^
    src/types.cpp ^
    2>&1

if %errorlevel% equ 0 (
    echo.
    echo [SUCCESS] Build completed!
    echo Executable: packet_analyzer.exe
    echo.
    echo To run the program:
    echo   packet_analyzer.exe test_dpi.pcap output.pcap
    echo.
) else (
    echo.
    echo [ERROR] Build failed!
    echo Make sure you have MinGW GCC installed and in your PATH
    echo.
)

pause
