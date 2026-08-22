import time
import random
import sys

# ANSI Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BOLD = "\033[1m"
RESET = "\033[0m"

def print_banner():
    banner = f"""{CYAN}{BOLD}
    =======================================================
             AEGIS AUTONOMOUS // CORE ENGINE v0.1.4
          Project 01: Real-Time Cyber Defense Daemon
    ======================================================={RESET}
    """
    print(banner)

def stream_logs():
    print(f"{GREEN}[INIT]{RESET} Initializing Aegis Perception Engine (Layer 1)...")
    time.sleep(0.8)
    print(f"{GREEN}[INIT]{RESET} Neural Reasoning Engine loaded (Layer 2)...")
    time.sleep(0.8)
    print(f"{GREEN}[INIT]{RESET} Autonomous Quarantine Protocol armed (Layer 3)...")
    time.sleep(1.0)
    print(f"{CYAN}[DAEMON ACTIVE]{RESET} Monitoring network interfaces [eth0, wlan0]...\n")

    threat_types = [
        ("CVE-2026-X8801 - Zero-Day Payload Injection", "Port 8443 (API Gateway)", "CRITICAL"),
        ("Distributed SYN Flood & Memory Hijack", "Port 443 (Edge Router)", "HIGH"),
        ("Unauthorized Lateral Movement Attempt", "Subnet 192.168.1.0/24", "CRITICAL")
    ]

    while True:
        # Normal Traffic Simulation
        ip = f"192.168.1.{random.randint(10, 250)}"
        latency = round(random.uniform(0.12, 0.45), 3)
        print(f"{RESET}[INSPECT] Inbound packet from {ip} -> Latency: {latency}s | Integrity: {GREEN}VERIFIED{RESET}")
        time.sleep(random.uniform(0.3, 0.7))

        # Threat Trigger (Randomized)
        if random.random() < 0.25:
            threat, vector, severity = random.choice(threat_types)
            print(f"\n{RED}{BOLD}[!] ANOMALY DETECTED: {threat}{RESET}")
            print(f"{YELLOW}[ANALYZING] Attack Vector: {vector} | Severity: {severity}{RESET}")
            
            start_time = time.time()
            time.sleep(0.6) # Simulating sub-second reasoning
            
            print(f"{CYAN}[REASONING] Calculating blast radius... 1 endpoint isolated.{RESET}")
            time.sleep(0.4)
            
            elapsed = round(time.time() - start_time, 2)
            print(f"{GREEN}{BOLD}[ACTION TAKEN] Autonomous Isolation Complete in {elapsed}s.{RESET}")
            print(f"{GREEN}[STATUS] Malicious socket terminated. Hash cryptographically signed.{RESET}\n")
            time.sleep(1.5)

if __name__ == "__main__":
    print_banner()
    try:
        stream_logs()
    except KeyboardInterrupt:
        print(f"\n{RED}[SHUTDOWN] Aegis Daemon safely halted.{RESET}")
        sys.exit()
      
