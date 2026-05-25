#!/bin/bash
# Build script for Packet Analyzer

echo ""
echo "============================================"
echo "  Packet Analyzer Build Script"
echo "============================================"
echo ""

# Try using g++ with gnu++17
echo "Attempting to build with GCC..."
g++ -std=gnu++17 -O2 -I include -o packet_analyzer \
    src/main.cpp \
    src/pcap_reader.cpp \
    src/packet_parser.cpp \
    src/types.cpp \
    2>&1

if [ $? -eq 0 ]; then
    echo ""
    echo "[SUCCESS] Build completed!"
    echo "Executable: packet_analyzer"
    echo ""
    echo "To run the program:"
    echo "  ./packet_analyzer test_dpi.pcap output.pcap"
    echo ""
else
    echo ""
    echo "[ERROR] Build failed!"
    echo "Make sure you have GCC installed"
    echo ""
fi
