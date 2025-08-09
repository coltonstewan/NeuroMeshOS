import argparse
import subprocess
import sys
from pathlib import Path

def start_gateway():
    return subprocess.Popen([sys.executable, "-u", str(Path("services/gateway.py"))])

def start_sample_service():
    return subprocess.Popen([sys.executable, "-u", str(Path("nodes/sample_service.py"))])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gateway", action="store_true")
    parser.add_argument("--service", action="store_true")
    args = parser.parse_args()
    procs = []
    if args.gateway:
        procs.append(start_gateway())
    if args.service:
        procs.append(start_sample_service())
    try:
        for p in procs:
            p.wait()
    except KeyboardInterrupt:
        for p in procs:
            p.terminate()

if __name__ == "__main__":
    main()