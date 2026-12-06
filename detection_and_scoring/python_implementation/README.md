# Zero-Trust IoT Detection System

## Overview

This Python program was developed as part of our CSCI 401 group project, Evaluating Zero-Trust Security in IoT Networks.

The purpose of this program is to identify normal and abnormal IoT device behavior, calculate trust scores, classify devices, and recommend appropriate security responses.

## Program Files

| File | Description |
|---|---|
| device_registry.py | Stores registered devices and their authorized communication rules. |
| trust_scoring.py | Calculates trust scores and classifies devices. |
| behavior_detection.py | Evaluates device behavior and communication. |
| countermeasures.py | Recommends security responses and evaluates access restoration. |
| Zero_Trust_IoT_Detection.py | Main program that runs the five test scenarios. |

## Trust Scoring Rules

| Criteria | Points |
|---|---:|
| Registered device | +2 |
| Normal behavior | +2 |
| Authorized communication | +1 |
| Unknown device | -3 |
| Abnormal traffic | -2 |
| Unauthorized access | -3 |

## Trust Classification

| Trust Score | Classification |
|---|---|
| 3 or higher | Trusted |
| 0 to 2 | Suspicious |
| Below 0 | Untrusted |

## Security Countermeasures

- Trusted: Allow authorized communication.
- Suspicious: Restrict access and investigate.
- Untrusted: Block access and recommend isolation.
- Access restoration: Approve when the device meets the required trust and authorization conditions.

## Testing Results

| Test Scenario | Trust Score | Classification | Result |
|---|---:|---|---|
| Normal motion sensor communication | 5 | Trusted | Passed |
| Suspicious motion sensor behavior | 1 | Suspicious | Passed |
| Unauthorized destination | -1 | Untrusted | Passed |
| Rogue device communication | -8 | Untrusted | Passed |
| Motion sensor access restoration | 5 | Trusted | Passed |

All five predefined test scenarios produced the expected results.

## How to Run the Program

1. Install Python 3.
2. Download all five Python files.
3. Keep all five files in the same folder.
4. Open a terminal in that folder.
5. Run the following command:

```bash
python Zero_Trust_IoT_Detection.py
```

The program was tested using Python 3.14.0 in Visual Studio 2022. No additional Python libraries are required.

## Limitations

The program uses predefined communication scenarios to demonstrate Zero-Trust detection, trust scoring, and recommended countermeasures.

Abnormal traffic is supplied as a test input rather than automatically detected from live network traffic.

The program does not directly control Cisco Packet Tracer or enforce network restrictions. All five tests passed, but this does not establish real-world detection accuracy.

## Future Improvements

- Integrate network traffic and testing results.
- Automate abnormal traffic detection.
- Expand testing to include additional IoT devices.
- Evaluate detection accuracy and false-positive rates.
- Automate security responses and access restoration.
