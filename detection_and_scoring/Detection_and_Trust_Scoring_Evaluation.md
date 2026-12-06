# Detection and Trust Scoring Evaluation

## 1. Overview

This evaluation compares the results of our Python-based Zero-Trust IoT detection system with the network testing performed in Cisco Packet Tracer.

The purpose is to determine whether our trust-scoring system correctly identifies normal behavior, suspicious activity, unauthorized communication, and rogue devices. The evaluation also examines the effectiveness of the recommended security countermeasures.

## 2. Python Detection Test Results

The Python program was tested using five predefined scenarios.

| Test Scenario | Trust Score | Classification | Result |
|---|---:|---|---|
| Normal motion sensor communication | 5 | Trusted | Passed |
| Suspicious motion sensor behavior | 1 | Suspicious | Passed |
| Unauthorized destination | -1 | Untrusted | Passed |
| Rogue device communication | -8 | Untrusted | Passed |
| Motion sensor access restoration | 5 | Trusted | Passed |

All five predefined scenarios produced the expected classifications and security recommendations.

## 3. Packet Tracer Evidence

### Normal Device Communication

The motion sensor successfully communicated with the IoT Server using TCP port 80.

- Source IP: 192.168.10.11
- Destination IP: 192.168.30.10
- ACL decision: Permitted
- TCP connection: Established
- Python trust score: 5
- Classification: Trusted

The Packet Tracer results support the Python program's recommendation to allow authorized communication.

Evidence:
- MotionSensor_HTTP_ACL_Permitted.png
- MotionSensor_TCP_Connection_Established.png

### Unauthorized Destination

The motion sensor attempted to communicate with the Video Server instead of its authorized IoT Server.

- Source IP: 192.168.10.11
- Destination IP: 192.168.30.20
- ACL decision: Denied and dropped
- Python trust score: -1
- Classification: Untrusted

The results demonstrate that a registered device should not automatically be trusted when it attempts unauthorized communication.

Evidence:
- Restriction_MotionSensor_VideoServer_ACL_Deny.png

### Rogue Device Communication

The rogue device attempted to communicate with the IoT Server before and after the ACL restrictions were applied.

| Measurement | Before ACL | After ACL | After Quarantine |
|---|---:|---:|---:|
| Packets sent | 4 | 4 | 4 |
| Packets received | 3 | 0 | 0 |
| Packets lost | 1 | 4 | 4 |
| Packet loss | 25% | 100% | 100% |
| Communication success | 75% | 0% | 0% |

The Python program assigned the rogue device a trust score of -8 and classified it as Untrusted. The recommended response was to block access and isolate the device.

The Packet Tracer results support this recommendation because the rogue device could no longer successfully communicate with the IoT Server after the security restrictions were applied.

Evidence:
- Rogue_to_IoT_Before_ACL.png
- Rogue_to_IoT_After_ACL.png
- Rogue_Quarantine_VLAN99.png
- Rogue_Quarantine_Ping_Blocked.png

### Access Restoration

The rogue device regained communication with the IoT network gateway but remained unable to communicate with the protected IoT Server.

| Destination | Packets Sent | Packets Received | Packet Loss |
|---|---:|---:|---:|
| Gateway (192.168.10.1) | 4 | 4 | 0% |
| IoT Server (192.168.30.10) | 4 | 0 | 100% |

These results demonstrate that limited network access can be restored without granting unrestricted access to protected resources.

The Python restoration test used a trusted motion sensor rather than the rogue device. Therefore, the two restoration scenarios are related but are not an exact match.

Evidence:
- Restoration_Gateway_Ping_Success.png
- Restoration_IoT_Server_Access_Denied.png

## 4. Detection Effectiveness

| Python Test | Packet Tracer Validation |
|---|---|
| Normal communication | Supported |
| Suspicious behavior | Not directly verified |
| Unauthorized destination | Supported |
| Rogue device communication | Supported |
| Access restoration | Different scenario |

### Evaluation Metrics

| Metric | Result |
|---|---|
| Total Python test scenarios | 5 |
| Successful Python test scenarios | 5 |
| Python test pass rate | 100% |
| Packet Tracer evidence screenshots reviewed | 9 |
| Directly supported Python scenarios | 3 |
| Direct scenario coverage | 60% |
| Rogue device packet loss after ACL | 100% |
| Rogue device packet loss after quarantine | 100% |

The Python test pass rate was calculated as follows:

5 / 5 x 100 = 100%

The direct Packet Tracer scenario coverage was calculated as follows:

3 / 5 x 100 = 60%

The 60% represents the percentage of Python test scenarios directly supported by the reviewed Packet Tracer evidence. It does not represent detection accuracy or a failure rate.

## 5. Security Countermeasure Effectiveness

| Classification | Recommended Response |
|---|---|
| Trusted | Allow authorized communication |
| Suspicious | Restrict access and investigate |
| Untrusted | Block access and recommend isolation |

The Packet Tracer testing demonstrated that ACL restrictions and VLAN quarantine were effective in preventing the tested unauthorized communication.

The restoration testing also demonstrated that limited connectivity could be restored while protected resources remained inaccessible.

## 6. Limitations

- The Python program uses predefined test scenarios.
- The program does not monitor live network traffic.
- Security responses are recommended by Python rather than automatically enforced.
- Suspicious behavior was not directly verified using the reviewed Packet Tracer evidence.
- The Python and Packet Tracer restoration scenarios involved different devices.
- Additional testing is needed to calculate reliable detection accuracy, false-positive rates, and false-negative rates.

## 7. Future Improvements

- Connect the detection system to real network traffic.
- Automatically update trust scores based on device behavior.
- Test additional IoT devices and attack scenarios.
- Automate security responses when suspicious or unauthorized behavior is detected.
- Perform additional testing to measure detection accuracy and false-positive rates.
- Continuously evaluate devices before restoring access.

## 8. Conclusion

The Python-based detection and trust-scoring system successfully classified all five predefined test scenarios and recommended appropriate security responses.

The Packet Tracer evidence supported the recommendations for normal communication, unauthorized destinations, and rogue device communication. The network testing also demonstrated the effectiveness of ACL restrictions, VLAN quarantine, and limited access restoration.

Overall, the results demonstrate how device behavior detection, trust scoring, access control, and security countermeasures can work together to improve IoT network security using a Zero-Trust approach.

## 9. Project Evidence and Supporting Files

- [Python Implementation](python_implementation/)
- [Trust Scoring System](Trust_Scoring_System.md)
- [Normal and Abnormal IoT Behavior](Normal_and_Abnormal_IoT_Behavior.md)
- [Excel Trust Scoring System](IoT_Trust_Scoring_System.xlsx)
- [Shared Packet Tracer Evidence](../shared_evidence/)
