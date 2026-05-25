# Quick Start Guide - Packet Analyzer

## 🚀 Running the Demo (Right Now!)

The demo is already set up and working. You have two options:

### Option 1: From VS Code Terminal
Press `Ctrl+Shift+`` to open terminal, then:
```powershell
python demo.py
```

### Option 2: Via VS Code Task
Press `Ctrl+Shift+B` and select "Run Demo"

---

## 📊 What the Demo Shows

The demo simulates a Deep Packet Inspection (DPI) engine processing network traffic:

✅ **Processes 4 sample packets** with various protocols
✅ **Extracts SNI/domains** from TLS connections
✅ **Detects blocked traffic** based on rules
✅ **Generates statistics** about the traffic flow

**Sample Output:**
- Google traffic → ALLOWED
- Facebook traffic → BLOCKED
- DNS queries → Inspected and BLOCKED (YouTube)
- HTTP traffic → ALLOWED

---

## 🛠️ Building the Actual C++ Project

Once you upgrade your compiler, the C++ project will be ready to build:

### Step 1: Install GCC 7+ (MinGW-w64)
Download from: https://www.mingw-w64.org/downloads/
- Choose x86_64 architecture
- Version: 11.x or higher
- Add to PATH

### Step 2: Build in VS Code
Press `Ctrl+Shift+B` and select "Build with GCC"

### Step 3: Run
Press `Ctrl+Shift+B` and select "Run Packet Analyzer"

---

## 📁 Project Structure

```
Packet_analyzer-main/
├── demo.py                    ← Interactive demo
├── build.bat                  ← Build script (Windows)
├── build.sh                   ← Build script (Linux/Mac)
├── include/
│   ├── dpi_engine.h          ← Main DPI system
│   ├── sni_extractor.h       ← Domain extraction
│   ├── rule_manager.h        ← Blocking rules
│   └── ...
├── src/
│   ├── dpi_mt.cpp            ← Multi-threaded engine
│   ├── pcap_reader.cpp       ← PCAP file reading
│   ├── packet_parser.cpp     ← Packet parsing
│   └── ...
└── .vscode/
    ├── tasks.json            ← Build/Run tasks
    ├── launch.json           ← Debug config
    └── README.md             ← Setup guide
```

---

## 🎯 Available VS Code Tasks

Press `Ctrl+Shift+B` to access:

1. **Build with GCC** - Compiles the C++ project
2. **Run Demo** (Default) - Runs the interactive demo
3. **Run Packet Analyzer** - Runs the compiled executable

Press `F5` to debug the project (once compiled).

---

## 📝 Key Features Demonstrated

### DPI Engine
- Deep inspection of packet payloads
- Application-layer protocol detection
- Rules-based traffic blocking

### SNI Extraction
- Extracts domain names from TLS handshakes
- Identifies services without deep inspection

### Rule Management
- Applies blocking rules
- Tracks allowed vs blocked traffic

### Multi-threading
- Processes packets in parallel
- Thread-safe queues for data flow

---

## 🔧 Troubleshooting

**Problem:** "GCC not found" or compiler errors
**Solution:** Install MinGW-w64 and add to PATH

**Problem:** "optional: No such file or directory"
**Solution:** Your GCC version is too old (need 7+)

**Problem:** Tasks not showing in Ctrl+Shift+B
**Solution:** Reload VS Code (Ctrl+K, Ctrl+R)

---

**Ready to run the demo?** Press `Ctrl+Shift+B` → Select "Run Demo" → Enter!
