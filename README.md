<div align="center">

# 🛡️ AEGIS OBLIVION
### Kernel-Level USB Defense, Hardware Quarantine & Biometric/OTP Attestation

[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://microsoft.com)
[![Language](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Security Focus](https://img.shields.io/badge/Security-Endpoint%20%7C%20BadUSB%20Defense-e63946?style=for-the-badge&logo=shield)](https://github.com/iblamedev)
[![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)](LICENSE)

<p align="center">
  <b>A zero-trust hardware gating engine that intercepts unauthorized mass storage devices, neutralizes rogue HID keystroke-injection vectors (BadUSB), and enforces administrative OTP verification prior to bus mounting.</b>
</p>

[Architecture](#-architecture) • [Threat Model](#-threat-model--mitigations) • [Core Capabilities](#-core-capabilities) • [Installation](#-quickstart) • [Disclaimer](#-security--disclaimer)

</div>

---

## ⚡ Overview

Conventional endpoint security focuses primarily on the network perimeter and disk scanning after a mount event has already occurred. AegisOblivion addresses physical bus attack surfaces by intercepting USB insertion events at the Windows Management Instrumentation (WMI) and kernel notification layers.

When an unverified USB device is inserted:
1. The hardware interface is immediately isolated before file-system drivers mount partitions.
2. The device VID/PID and serial metadata are evaluated against cryptographic enterprise allowlists.
3. If unauthorized, the device is held in quarantine until a time-based one-time password (TOTP) or administrative bypass token is validated.

---

## 🏛️ Architecture

```text
       [ USB Insertion Event ]
                 │
                 ▼
     ┌───────────────────────┐
     │  Kernel WMI Watchdog  │  ◄── Hook onto __InstanceCreationEvent (Win32_USBControllerDevice)
     └───────────┬───────────┘
                 │
                 ▼
     ┌───────────────────────┐
     │  Hardware Triage      │  ◄── Query VID, PID, Serial, PNPDeviceID & Class GUID
     └───────────┬───────────┘
                 │
        ┌────────┴────────┐
        ▼                 ▼
 [ Known Allowlist ]  [ Unknown / Rogue ]
        │                 │
        ▼                 ▼
 ┌──────────────┐  ┌─────────────────────────────────────────┐
 │ Mount Device │  │ Force Device Isolation & Port Lockdown  │
 └──────────────┘  └────────────────────┬────────────────────┘
                                        │
                                        ▼
                           ┌─────────────────────────┐
                           │ Challenge-Response GUI  │  ◄── Requires Authenticator TOTP (RFC 6238)
                           └────────────┬────────────┘
                                        │
                         ┌──────────────┴──────────────┐
                         ▼                             ▼
                 [ Valid Token ]               [ Invalid / Timeout ]
                         │                             │
                         ▼                             ▼
               ┌───────────────────┐        ┌─────────────────────┐
               │ Elevate & Authorize│       │ Revoke Bus Power &  │
               │ Write Audit Event  │       │ Write SOC Incident  │
               └───────────────────┘        └─────────────────────┘
```

---

## 🎯 Threat Model & Mitigations

| Threat Vector | Attack Mechanism | AegisOblivion Mitigation |
| :--- | :--- | :--- |
| BadUSB / Rubber Ducky | Emulates a high-speed HID keyboard to inject unauthorized shell scripts. | Dynamic keystroke rate limiter & strict HID vendor validation before input polling. |
| Data Exfiltration | Unauthorized flash storage used to transfer corporate secrets. | Automatic volume-unmount and partition dismount until secondary TOTP auth. |
| AutoRun / Dropper Malware | Execution of weaponized `.inf` or malicious binary stagers. | Zero-second mount gating prevents Windows Explorer from parsing partition metadata. |
| Vendor Spoofing | Forged VID/PID designed to mimic legitimate administrative devices. | Cryptographic challenge paired with serial hashing stored in a secure local database. |

---

## 🚀 Core Capabilities

- **Zero-Second Interception**: Listens directly to asynchronous device change notifications via `pywin32` and WMI COM interfaces.
- **Two-Factor Hardware Unlocking**: Supports RFC 6238 TOTP algorithms (Google Authenticator, Microsoft Authenticator) for field engineers.
- **Granular Device Policy**: Configure read-only storage mounting, complete bus lockdown, or designated maintenance windows.
- **Tamper-Evident Audit Logs**: Generates signed JSON/SQLite event records containing timestamps, device hashes, and workstation state for SIEM ingestion (Splunk/ChronoTrace).

---

## 💻 Quickstart

### Prerequisites
- Windows 10 or Windows 11 (64-bit)
- Python 3.10+
- Administrator privileges (required for Windows device driver manipulation)

### Installation
```bash
# Clone the repository
git clone https://github.com/iblamedev/aegisoblivion.git
cd aegisoblivion

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Launch AegisOblivion in elevated mode
python main.py --elevated
```

---

## 🔒 Security & Disclaimer

> **Disclaimer**: AegisOblivion is designed for enterprise endpoint fortification, academic defense research, and security audits. Ensure you test this software within an isolated laboratory environment before deploying across critical production systems.

---

<div align="center">

**Dev Balaji A**  
[LinkedIn](https://www.linkedin.com/in/dev-balaji) • [GitHub](https://github.com/iblamedev) • [Portfolio](https://devsky.space)

</div>
