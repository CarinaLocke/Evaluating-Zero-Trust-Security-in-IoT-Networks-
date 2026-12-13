
# 🛡️ Evaluating Zero-Trust Security in IoT Networks

![Cybersecurity](https://img.shields.io/badge/Focus-Cybersecurity-00599C?style=for-the-badge)
![Zero Trust](https://img.shields.io/badge/Architecture-Zero%20Trust-8A2BE2?style=for-the-badge)
![IoT](https://img.shields.io/badge/Network-IoT-009688?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Cisco](https://img.shields.io/badge/Cisco-Packet%20Tracer-1BA0D7?style=for-the-badge&logo=cisco&logoColor=white)
![Academic Project](https://img.shields.io/badge/Project-CS%20Capstone-orange?style=for-the-badge)

## 📖 Project Overview

The increasing adoption of Internet of Things (IoT) devices introduces significant cybersecurity challenges, including unauthorized access, device impersonation, compromised devices, and lateral movement within networks.

This capstone project evaluates the effectiveness of Zero-Trust security principles within a simulated IoT network using Cisco Packet Tracer and Python.

The proposed framework combines device authorization, network segmentation, behavioral evaluation, trust scoring, risk-based countermeasures, and controlled access restoration to protect network resources while preserving legitimate device functionality.

## 🎯 Project Objectives

- Establish a baseline IoT network and evaluate its security vulnerabilities.
- Implement least-privilege access through extended Access Control Lists (ACLs).
- Evaluate normal and abnormal IoT device behavior.
- Develop a rule-based trust-scoring system.
- Implement restriction, blocking, and quarantine countermeasures.
- Evaluate controlled access restoration.
- Identify limitations and propose long-term security improvements.

## 🏗️ Network Architecture

The simulated network is divided into four VLANs to separate devices and enforce network security policies.

| VLAN | Purpose | Subnet |
|---|---|---|
| VLAN 10 | IoT Devices | 192.168.10.0/24 |
| VLAN 20 | Security and Zero-Trust Controller | 192.168.20.0/24 |
| VLAN 30 | Protected Servers | 192.168.30.0/24 |
| VLAN 99 | Quarantine | 192.168.99.0/24 |

The network includes a Motion Sensor, Smart Camera, Thermostat, Door Lock, Rogue Device, Zero-Trust Controller, IoT Server, and Video Server.

## 🔐 Security Framework

### Prevention
- Device registration and authorization
- Least-privilege access
- Destination- and service-specific ACLs
- Network segmentation

### Detection
- Behavioral evaluation
- Rule-based trust scoring
- Trusted, Suspicious, and Untrusted classifications

### Countermeasures
- **Restriction:** Limit communication to explicitly authorized resources.
- **Blocking:** Deny unauthorized or prohibited communication.
- **Isolation:** Reassign untrusted devices to quarantine VLAN 99.
- **Controlled Restoration:** Restore authorized access after predefined security conditions are satisfied.

Trust-based decisions and network enforcement are manually coordinated in the current prototype.

## 📊 Experimental Results

| Evaluation Metric | Result |
|---|---|
| Targeted unauthorized communication blocked | 8/8 (100%) |
| Authorized communication maintained | 4/4 (100%) |
| Post-ACL Rogue Device ICMP packet loss | 100% |
| Selected quarantine ICMP packet loss | 100% |
| Restoration approval validation | 2/2 (100%) |

The experimental results demonstrate that the implemented security policies successfully blocked targeted unauthorized communication while preserving evaluated legitimate device connectivity.

Controlled restoration testing also demonstrated that authorized connectivity could be restored while maintaining restrictions on unauthorized destinations.

> **Evaluation Scope:** These results represent selected simulated experiments and predefined security conditions. They do not establish universal protection or real-world detection accuracy.

## 📂 Repository Structure

| Directory | Description |
|---|---|
| [countermeasures](./countermeasures) | Security responses, restoration procedures, evaluation findings, and long-term solutions |
| [detection_and_scoring](./detection_and_scoring) | Behavioral evaluation, trust-scoring methodology, and Python implementation |
| [final_zero_trust_IoT_network](./final_zero_trust_IoT_network) | Final network configuration and testing |
| [network_baseline](./network_baseline) | Baseline network setup and initial experiments |
| [network_drawing](./network_drawing) | Network topology and ACL configurations |
| [shared_evidence](./shared_evidence) | Experimental results, screenshots, and supporting evidence |

## 🚀 Getting Started

### Requirements

- Cisco Packet Tracer
- Python 3
- Microsoft Excel or a compatible spreadsheet application

### Exploring the Project

1. Clone or download this repository.
2. Open the baseline network configuration in Cisco Packet Tracer.
3. Compare the baseline configuration with the protected network.
4. Review the detection and trust-scoring implementation.
5. Explore the countermeasure and restoration experiments.
6. Review the shared experimental evidence and evaluation findings.

## ⚠️ Project Limitations

- Experiments were conducted within a simulated network environment.
- Trust-scoring inputs were predefined rather than continuously collected from live network traffic.
- Python security decisions and network enforcement were manually coordinated.
- Router-based ACLs did not address all same-VLAN communication.
- Cryptographic device authentication was not implemented.

## 🔮 Future Recommendations

- Automate network enforcement through APIs and programmable infrastructure.
- Implement continuous monitoring using NetFlow and intrusion detection systems.
- Introduce certificate-based device authentication and mutual TLS.
- Strengthen network segmentation through microsegmentation.
- Conduct periodic security policy reviews and vulnerability assessments.
- Evaluate the framework using physical IoT devices and larger network environments.

## 👥 Project Team

| Team Member | Project Responsibilities |
|---|---|
| Carina | Network topology, configuration, and experimental setup |
| Nephie | Device identity, authorization, and prevention mechanisms |
| Bryan | Behavioral detection, trust scoring, and Python implementation |
| Maria | Countermeasures, controlled restoration, experimental evaluation, and long-term security solutions |

## 📚 References

- [NIST SP 800-207 — Zero Trust Architecture](https://doi.org/10.6028/NIST.SP.800-207)
- [NIST SP 800-213 — IoT Device Cybersecurity Guidance](https://doi.org/10.6028/NIST.SP.800-213)
- [CISA — Zero Trust Maturity Model](https://www.cisa.gov/zero-trust-maturity-model)
- [Cisco — Technical Documentation](https://www.cisco.com/)

---

**John Jay College of Criminal Justice | CUNY**

Computer Science and Information Security — Capstone Project

2026
