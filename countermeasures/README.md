# Countermeasure Response Plan

**Project:** Evaluating Zero-Trust Security in IoT Networks  
**Contributor:** Maria  
**Status:** Countermeasure testing, scenario-response integration, and controlled restoration validation completed. Trust-based network enforcement remains manual.

## 1. Restriction

Restriction involves limiting an IoT device's network access to approved destinations and services rather than denying all communication. In our Cisco Packet Tracer network, the `IOT-POLICY` access control list (ACL) is configured on router subinterface `GigabitEthernet0/0.10` to permit specific IoT devices to communicate with their designated servers over HTTP while denying other routed traffic. This supports the Zero-Trust principle of least-privilege access.

## 2. Blocking

Blocking involves denying unauthorized communication attempts to prevent devices from accessing prohibited network resources. Our `IOT-POLICY` ACL contains a `deny ip any any` rule, which denies traffic that does not match an earlier permit rule.

During testing, the Rogue Device (`192.168.10.50`) successfully received 3 out of 4 ping replies from the IoT Server (`192.168.30.10`) before ACL protection. After ACL protection, the same test received 0 out of 4 successful replies. This provides evidence that the configured ACL prevented the tested ICMP communication.

## 3. Isolation

Isolation involves separating suspicious or untrusted devices from protected network resources until they can be investigated and verified. Our network includes a quarantine subnet associated with VLAN 99 (`192.168.99.0/24`).

The `QUARANTINE-POLICY` ACL is configured inbound on router subinterface `GigabitEthernet0/0.99` and contains a `deny ip any any` rule. This is intended to prevent devices assigned to the quarantine VLAN from sending IP traffic through the router.

Isolation was tested by manually assigning the Rogue Device to VLAN 99 through switch port Fa0/4 and configuring its IP address as 192.168.99.50. ICMP tests to the IoT Server (192.168.30.10) and Video Server (192.168.30.20) both resulted in 0/4 successful replies (100% packet loss). The router's QUARANTINE-POLICY ACL also recorded deny-rule matches.

These results demonstrate that the configured isolation mechanism prevented the tested routed ICMP communication with both protected servers. However, other protocols and communication within the same VLAN were not evaluated.

## 4. Integrated Trust Classification and Countermeasure Responses

The countermeasure response plan incorporates Bryan's implemented trust-scoring system and Nephie's documented identity and authorization policies.

| Trust Score | Classification | Recommended Response |
|---|---|---|
| 3 or higher | Trusted | Allow authorized communication |
| 0–2 | Suspicious | Restrict access and investigate |
| Below 0 | Untrusted | Block access and recommend isolation |

Trust classifications support response decisions but do not override mandatory authorization rules. Unauthorized communication must remain blocked regardless of a device's trust score.

Bryan's Python implementation evaluates device registration, authorization, supplied behavior observations, and trust scores to recommend appropriate responses. Network enforcement is performed manually in Cisco Packet Tracer using ACLs and VLAN reassignment.

Restriction, blocking, isolation, and controlled restoration have been experimentally evaluated. The Python implementation's restoration approval function was tested using predefined registration, authorization, behavior, and trust classification conditions. Both approval and denial tests produced the expected decisions.

Following simulated restoration approval, the original network access policy was manually restored in Cisco Packet Tracer. Subsequent testing confirmed that authorized TCP connectivity was successfully restored while unauthorized communication remained blocked.

The evaluation demonstrates manual coordination between trust-based decision logic and network enforcement. Automated integration remains a future development objective.
## 5. Access-Restoration Procedure

Access restoration is the process of allowing a previously restricted or isolated IoT device to regain authorized network access after its security status has been reevaluated. In our Zero-Trust network, access will not be restored automatically just because a device returns to normal behavior.

Before restoring access, the following conditions must be satisfied:

1. **Identity Verification:** The device must be registered and recognized as an approved device within the network.
2. **Authorization Verification:** The device must have permission to communicate with the requested destination and service.
3. **Behavior Verification:** The device must demonstrate normal network behavior, and the original suspicious activity or policy violation must be resolved.
4. **Trust Score Reevaluation:** The device's trust score must be recalculated using the team's approved scoring criteria. The device must meet the required classification threshold for restoration.
5. **Controlled Restoration and Retesting:** Once all conditions are satisfied, the device may be returned to its authorized network access level. Legitimate communication must be tested to confirm successful restoration, while unauthorized communication must remain blocked.

If any of these conditions are not satisfied, the device will remain restricted or isolated until the issue is resolved.

For our Cisco Packet Tracer implementation, restoration may involve removing a device from the quarantine VLAN, restoring its approved VLAN assignment, or adjusting an ACL according to the team's documented security policy. Any configuration changes must preserve protections for other devices.

All restoration attempts will be recorded in the shared test-results spreadsheet, including the device identity, reason for restriction or isolation, verification results, trust classification, configuration changes, and retest outcomes.

### Implementation and Validation Results

**Experiment 1 — Network Connectivity Restoration**

The technical restoration procedure was tested in Cisco Packet Tracer by manually moving the Rogue Device from VLAN 99 back to VLAN 10 and restoring its original IP configuration.

After restoration, the device successfully communicated with the VLAN 10 gateway (`192.168.10.1`), receiving 4/4 ping replies, while communication with the IoT Server (`192.168.30.10`) remained blocked, receiving 0/4 replies.

This experiment demonstrated that network connectivity could be partially restored without removing existing access restrictions.

**Experiment 2 — Integrated Restoration Approval**

A second restoration experiment was conducted using the registered Motion Sensor (`192.168.10.11`). A temporary ACL named `RESTORATION-TEST` was applied to block the device's normally authorized communication with the IoT Server.

Bryan's Python restoration approval function was then evaluated using predefined security conditions.

| Validation Test | Expected Result | Actual Result |
|---|---|---|
| Restoration conditions not satisfied | Denied | Denied |
| Restoration conditions satisfied | Approved | Approved |
| Authorized TCP communication before restoration | Blocked | Blocked |
| Authorized TCP communication after restoration | Permitted | TCP connection established |
| Unauthorized Video Server access after restoration | Blocked | Blocked |

Following simulated restoration approval, the original `IOT-POLICY` ACL was manually reapplied. The Motion Sensor successfully established a TCP connection with its authorized IoT Server, while its connection attempt to the unauthorized Video Server remained blocked.

All five validation outcomes matched their expected results.

### Final Implementation Status

The countermeasure response mechanisms and controlled restoration procedure have been experimentally evaluated. The results demonstrate that authorized connectivity can be restored without granting unrestricted access to protected resources.

The Python restoration checks used predefined security conditions rather than independently verified live network observations. Network enforcement was performed manually, and automated identity authentication, continuous behavior monitoring, trust-score reevaluation during restoration, and automatic policy enforcement remain future development objectives.

Detailed experimental results, supporting evidence, limitations, and long-term security recommendations are documented in `Evaluation_Findings.md` and the shared test-results spreadsheet.
