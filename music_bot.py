#!/usr/bin/env python3
"""Discord music player with queue and search"""
import argparse
def main():
 p=argparse.ArgumentParser(description="Discord music player with queue and search")
 p.add_argument("--version",action="store_true")
 args=p.parse_args()
 if args.version:print("music-bot v0.1.0");return
 print(f"[12:00] music-bot ready")
if __name__=="__main__":main()
