# VS Code Setup for Packet Analyzer

## Current Status
- ✅ VS Code configuration files created (.vscode/ directory)
- ✅ Build scripts created (build.bat and build.sh)
- ⚠️ GCC 6.3.0 installed (needs GCC 7+ for C++17 support)

## Issue
The current MinGW installation (GCC 6.3.0) doesn't have full C++17 support needed for this project. The code uses `std::optional` which is a C++17 feature.

## Solution Options

### Option 1: Install Newer MinGW-w64 (Recommended)
1. Download MinGW-w64 from: https://www.mingw-w64.org/downloads/
2. Choose:
   - Architecture: x86_64
   - Version: Latest (11.x or higher)
   - Threads: posix
   - Exception: seh
3. Install to a known location (e.g., `C:\mingw-w64`)
4. Add to PATH:
   - Control Panel → Environment Variables
   - Add `C:\mingw-w64\bin` to PATH
5. Verify: Open new terminal and run `g++ --version` (should show 11.x or higher)

### Option 2: Use Windows Package Manager (Easier)
If you have Chocolatey installed:
```powershell
choco install mingw --version=11.2.0
```

If you have Windows Package Manager installed:
```powershell
winget install mingw
```

### Option 3: Use Visual Studio C++ Tools
If you install Visual Studio 2022 with C++ workload:
1. Open Visual Studio Installer
2. Select "Desktop development with C++"
3. Install
4. Use Visual Studio to build the project

## Building the Project

### After Installing Newer GCC:
In VS Code Terminal, run:
```powershell
.\build.bat
```

Or directly:
```powershell
g++ -std=c++17 -O2 -I include -o packet_analyzer.exe `
    src/main.cpp src/pcap_reader.cpp src/packet_parser.cpp src/types.cpp
```

### Running the Project:
In VS Code, press `Ctrl+Shift+B` to build, then press `F5` to run.

Or from terminal:
```powershell
.\packet_analyzer.exe test_dpi.pcap output.pcap
```

## VS Code Tasks Available
- **Build with GCC** (Ctrl+Shift+B) - Compiles the project
- **Run Packet Analyzer** - Runs the compiled executable
- Debug with F5 - Launches debugger

## Files Created
- `.vscode/settings.json` - C++ compiler settings
- `.vscode/tasks.json` - Build tasks
- `.vscode/launch.json` - Debug configuration  
- `.vscode/c_cpp_properties.json` - IntelliSense configuration
- `build.bat` - Windows build script
- `build.sh` - Linux/Mac build script

## Next Steps
1. Install a newer MinGW version (Option 1 recommended)
2. Update your PATH to include the new compiler
3. Open new VS Code terminal
4. Press Ctrl+Shift+B to build
