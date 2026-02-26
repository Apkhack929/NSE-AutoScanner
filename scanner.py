#!/usr/bin/env python3
import subprocess
import argparse
import datetime
import os
import sys
from colorama import Fore, Style, init

init(autoreset=True)

VERSION = "7.0-a1"

def banner():
    print(Fore.CYAN + r"""
   ██████╗ ██╗      █████╗  ██████╗██╗  ██╗
   ██╔══██╗██║     ██╔══██╗██╔════╝██║ ██╔╝
   ██████╔╝██║     ███████║██║     █████╔╝ 
   ██╔══██╗██║     ██╔══██║██║     ██╔═██╗ 
   ██████╔╝███████╗██║  ██║╚██████╗██║  ██╗
   ╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝

        BlackRecon v7-a1
        Defensive NSE Scanner
    """ + Style.RESET_ALL)

def run_scan(target, mode):
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    if not os.path.exists("reports"):
        os.makedirs("reports")
    report_file = f"reports/report_{target}_{mode}_{timestamp}.txt"

    if mode == "fast":
        command = ["nmap", "-sT", "-F", "--script", "default,safe", target]
    elif mode == "deep":
        command = ["nmap", "-sT", "-sV", "-O", "--script", "default,vuln", target]
    elif mode == "web":
        command = ["nmap", "-p", "80,443", "--script",
                   "http-enum,http-title,ssl-enum-ciphers", target]
    else:
        print(Fore.RED + "[!] Invalid mode selected." + Style.RESET_ALL)
        sys.exit(1)

    print(Fore.GREEN + f"\n[+] Running {mode} scan on {target}...\n" + Style.RESET_ALL)

    with open(report_file, "w") as report:
        process = subprocess.Popen(command, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, text=True)
        for line in process.stdout:
            print(line.strip())
            report.write(line)

    print(Fore.YELLOW + f"\n[+] Report saved as {report_file}\n" + Style.RESET_ALL)

if __name__ == "__main__":
    banner()

    parser = argparse.ArgumentParser(
        description=f"BlackRecon v{VERSION} - Defensive NSE Scanner")
    parser.add_argument("target", help="Target IP or domain")
    parser.add_argument("--mode", choices=["fast", "deep", "web"],
                        default="fast", help="Scan mode")
    parser.add_argument("--version", action="store_true", help="Show version")

    args = parser.parse_args()

    if args.version:
        print(Fore.CYAN + f"BlackRecon v{VERSION}" + Style.RESET_ALL)
        sys.exit(0)

    run_scan(args.target, args.mode)
