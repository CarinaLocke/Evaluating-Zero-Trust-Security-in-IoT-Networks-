# Prevention implementation report
Nephie Douyon | Evaluating Zero-Trust Security in IoT Networks

## Objective
Evaluate least-privilege and default-deny enforcement and improve an overly broad gateway ICMP permission in a separate Packet Tracer copy.

## Method
I reviewed the team device inventory and router ACL, reproduced authorized and unauthorized traffic tests, and inspected packet processing in Simulation Mode. I then tested the Rogue Device's gateway access, removed the subnet-wide ICMP permit, and inserted four host-specific permits before the default deny. The original TCP permits and quarantine policy were preserved.

## Results
Before modification the Rogue Device received four of four gateway ping replies (0% loss), with four matches on rule 50. After modification it received zero of four successful replies (100% loss), with four matches on rule 60. The Motion Sensor retained gateway connectivity (successful ICMP PDU, one rule 50 match) and authorized TCP connectivity to the IoT Server (successful PDU). The TCP CLI counter showed zero, but the OSI Model explicitly confirmed the packet matched the rule 10 permit statement. Earlier independent tests confirmed Motion Sensor authorized connectivity and unauthorized destination denial; the Rogue Device web request timed out. Other authorized devices recorded permit matches, but their individual PDU outcomes were not supplied.

## Interpretation and limitations
The improvement blocked all four tested unauthorized gateway echo requests while preserving the tested legitimate flows. It does not prevent source-IP spoofing, same-VLAN lateral movement, or abnormal traffic within approved flows. The other three approved devices were not independently retested after the modification. No claim of full Zero Trust authentication or network-wide prevention is made.

## Group report additions
### Section 3.1 — Prevention protocols and algorithms
The prevention layer uses VLAN segmentation and inbound extended ACLs to enforce source-IP and destination/service restrictions. The initial subnet-wide gateway ICMP permission was refined into four host-specific permits. Independent testing demonstrated that the Rogue Device's gateway ping success fell from four of four to zero of four while the Motion Sensor retained authorized gateway and server connectivity.

### Section 4.2 — Individual contribution
Nephie Douyon reviewed the device inventory and authorization policy, independently tested permitted and denied flows, recorded a prevention demonstration, identified and reproduced the broad gateway ICMP permission, implemented host-specific ACL rules in a separate network copy, and verified the improvement with before-and-after ping results, ACL counters, and Simulation Mode evidence.

## Evidence
See Prevention_Test_Results.xlsx, Testing_Screenshots/, ACL_Improvement_Commands.txt, and Demo.mp4. The demo shows the original prevention controls, not the later ICMP improvement. Sources: team router configuration, team baseline instructions, and individual Packet Tracer outputs supplied during testing.
