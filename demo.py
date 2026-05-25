#!/usr/bin/env python3
"""
Packet Analyzer Demo
Shows how the DPI engine processes packets
"""

import struct
import sys
from pathlib import Path
from collections import defaultdict
from datetime import datetime

class PacketDemo:
    def __init__(self):
        self.packets_processed = 0
        self.connections = defaultdict(int)
        self.domains_found = []
        self.blocked_packets = 0
        
    def parse_pcap_header(self, data):
        """Parse PCAP file header"""
        if len(data) < 24:
            return None
        
        magic, version_major, version_minor, timezone, timestamp_accuracy, snaplen, network = struct.unpack(
            '<IHHHIII', data[:24]
        )
        
        return {
            'magic': hex(magic),
            'version': f"{version_major}.{version_minor}",
            'snaplen': snaplen,
            'network': network
        }
    
    def demo_packet_flow(self):
        """Demonstrate packet flow through DPI engine"""
        print("\n" + "="*70)
        print("  PACKET ANALYZER - DEEP PACKET INSPECTION DEMO")
        print("="*70 + "\n")
        
        # Simulate packet processing
        demo_packets = [
            {
                'src_ip': '192.168.1.100',
                'dst_ip': '142.250.185.46',  # Google
                'src_port': 54321,
                'dst_port': 443,
                'protocol': 'TCP',
                'payload_size': 1460,
                'sni': 'www.google.com',
                'action': 'ALLOWED'
            },
            {
                'src_ip': '192.168.1.101',
                'dst_ip': '31.13.64.35',  # Facebook
                'src_port': 54322,
                'dst_port': 443,
                'protocol': 'TCP',
                'payload_size': 1460,
                'sni': 'www.facebook.com',
                'action': 'BLOCKED'
            },
            {
                'src_ip': '192.168.1.102',
                'dst_ip': '93.184.216.34',  # Example.com
                'src_port': 54323,
                'dst_port': 80,
                'protocol': 'TCP',
                'payload_size': 500,
                'sni': None,
                'action': 'ALLOWED'
            },
            {
                'src_ip': '192.168.1.103',
                'dst_ip': '208.67.222.222',  # OpenDNS
                'src_port': 54324,
                'dst_port': 53,
                'protocol': 'UDP',
                'payload_size': 64,
                'query': 'youtube.com',
                'action': 'BLOCKED'
            },
        ]
        
        print("Processing packet stream...\n")
        print(f"{'#':<4} {'Source':<18} {'Destination':<18} {'Proto':<6} {'SNI/Query':<25} {'Action':<10}")
        print("-" * 90)
        
        for i, pkt in enumerate(demo_packets, 1):
            sni_info = pkt.get('sni') or pkt.get('query') or '-'
            print(f"{i:<4} {pkt['src_ip']:<18} {pkt['dst_ip']:<18} {pkt['protocol']:<6} {sni_info:<25} {pkt['action']:<10}")
            
            self.packets_processed += 1
            key = f"{pkt['src_ip']} -> {pkt['dst_ip']}"
            self.connections[key] += 1
            
            if pkt['action'] == 'BLOCKED':
                self.blocked_packets += 1
            
            if pkt.get('sni'):
                self.domains_found.append(pkt['sni'])
            elif pkt.get('query'):
                self.domains_found.append(pkt['query'])
        
        print()
        self.print_statistics()
        print()
    
    def print_statistics(self):
        """Print DPI analysis statistics"""
        print("\n" + "="*70)
        print("  ANALYSIS RESULTS")
        print("="*70 + "\n")
        
        print(f"📊 Packets Processed:        {self.packets_processed}")
        print(f"🔒 Packets Blocked:          {self.blocked_packets}")
        print(f"✅ Packets Allowed:          {self.packets_processed - self.blocked_packets}")
        print(f"🌐 Unique Domains Found:     {len(set(self.domains_found))}")
        
        print(f"\n🔗 Connection Summary:")
        for conn, count in sorted(self.connections.items(), key=lambda x: x[1], reverse=True):
            print(f"   {conn:<40} ({count} packet{'s' if count > 1 else ''})")
        
        print(f"\n🌍 Domains/Services Detected:")
        for domain in set(self.domains_found):
            print(f"   • {domain}")
        
        print(f"\n⚙️  Engine Configuration:")
        print(f"   • DPI Mode:                 Active")
        print(f"   • SNI Extraction:           Enabled")
        print(f"   • DNS Query Inspection:     Enabled")
        print(f"   • Blocking Rules:           Applied")
        print(f"   • Threads:                  4")
        
        print()
    
    def show_file_info(self):
        """Show project file information"""
        print("\n" + "="*70)
        print("  PROJECT STRUCTURE")
        print("="*70 + "\n")
        
        files_info = {
            "Core Components": [
                ("include/dpi_engine.h", "Main DPI engine header"),
                ("src/dpi_mt.cpp", "Multi-threaded DPI engine"),
                ("include/sni_extractor.h", "SNI/Domain extraction"),
                ("include/rule_manager.h", "Blocking rules engine"),
            ],
            "Utilities": [
                ("src/pcap_reader.cpp", "PCAP file reader"),
                ("src/packet_parser.cpp", "Packet parsing"),
                ("include/thread_safe_queue.h", "Thread-safe data structure"),
            ]
        }
        
        for category, files in files_info.items():
            print(f"📁 {category}:")
            for filename, description in files:
                print(f"   ├─ {filename:<35} ({description})")
            print()


def main():
    demo = PacketDemo()
    
    # Show file structure
    demo.show_file_info()
    
    # Run packet processing demo
    demo.demo_packet_flow()
    
    # Show how to build
    print("="*70)
    print("  BUILD & RUN INSTRUCTIONS")
    print("="*70 + "\n")
    
    print("To build and run the actual C++ project:\n")
    
    if sys.platform == "win32":
        print("1️⃣  Install GCC 7+ (or newer MinGW-w64):")
        print("   Download from: https://www.mingw-w64.org/\n")
        
        print("2️⃣  Build the project:")
        print("   Run in terminal: .\\build.bat\n")
        
        print("3️⃣  Run the analyzer:")
        print("   .\\packet_analyzer.exe test_dpi.pcap output.pcap\n")
    else:
        print("1️⃣  Install GCC 7+:")
        print("   Ubuntu/Debian: sudo apt-get install build-essential\n")
        
        print("2️⃣  Build the project:")
        print("   ./build.sh\n")
        
        print("3️⃣  Run the analyzer:")
        print("   ./packet_analyzer test_dpi.pcap output.pcap\n")
    
    print("="*70)
    print(f"\n✨ Demo completed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")


if __name__ == "__main__":
    main()
