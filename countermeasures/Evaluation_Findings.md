# Countermeasure Evaluation Findings

## 1. Unauthorized Access Before and After ACL Enforcement

During baseline testing, the Rogue Device (`192.168.10.50`) attempted to communicate with the IoT Server (`192.168.30.10`) using ICMP. Before ACL enforcement, the device received three successful replies out of four attempts, demonstrating that the tested communication was possible without the security policy.

After the `IOT-POLICY` ACL was applied, the same communication attempt resulted in zero successful replies out of four. A subsequent retest also resulted in zero successful replies.

These observations demonstrate that ACL enforcement prevented the tested unauthorized ICMP communication while maintaining a consistent blocking result across the two post-enforcement runs.

Additional testing demonstrated that the Motion Sensor (`192.168.10.11`) could establish an authorized TCP connection to the IoT Server on port 80. However, a complete HTTP application-layer response was not verified.

The Rogue Device was also assigned to VLAN 99, where its attempted ICMP communication with the IoT Server resulted in four unsuccessful replies. The router's `QUARANTINE-POLICY` ACL recorded four matches on its deny rule, supporting the conclusion that the quarantine policy blocked the tested routed traffic.

These results provide initial evidence that the configured security controls can distinguish between permitted and prohibited network communication. However, the findings are limited to the devices, protocols, and scenarios tested.

## 2. Mapping Suspicious Scenarios to Security Responses

Security responses are determined using device registration, authorization, observed behavior, policy violations, and trust classifications. The response mapping incorporates Bryan's trust-scoring implementation and Nephie's documented authorization policies.

| Scenario | Trust Score | Classification | Recommended Response |
|---|---:|---|---|
| Registered device exhibiting normal behavior and accessing an authorized destination | +5 | Trusted | Allow authorized communication |
| Registered device exhibiting abnormal behavior while accessing an authorized destination | +1 | Suspicious | Restrict access and investigate |
| Registered device accessing an unauthorized destination under the evaluated conditions | -1 | Untrusted | Block access and recommend isolation |
| Unknown device exhibiting abnormal behavior and attempting unauthorized access | -8 | Untrusted | Block access and recommend isolation |
| Registered device satisfying restoration approval conditions | +5 | Trusted | Approve controlled restoration |

The scores shown represent the specific predefined scenarios evaluated in Bryan's Python implementation rather than fixed scores for every possible occurrence of these activities.

### Relationship to Experimental Results

**Allow:** The Motion Sensor successfully established a TCP connection with the IoT Server on port 80, demonstrating that the ACL permitted the tested authorized communication.

**Restrict:** The `IOT-POLICY` ACL limits devices to approved destinations and services. Testing confirmed that the Motion Sensor could communicate with its authorized IoT Server while its connection attempt to the unauthorized Video Server was denied.

**Block:** The Rogue Device received zero successful ICMP replies from the IoT Server after ACL enforcement. The result was reproduced during subsequent testing.

**Isolate:** The Rogue Device was manually reassigned to VLAN 99. ICMP communication with both protected servers was unsuccessful, and the `QUARANTINE-POLICY` ACL recorded deny-rule matches.

**Investigate:** Suspicious classifications indicate that further investigation and an appropriate security response are required. Automated alert generation and investigation workflows were not implemented.

### Integration and Limitations

Mandatory authorization rules remain enforced regardless of trust classification. A Trusted classification does not grant permission to access unauthorized destinations or services.

The Python implementation calculates trust scores, assigns classifications, and recommends countermeasures using predefined scenario inputs. ACL enforcement and VLAN reassignment are performed separately and manually in Cisco Packet Tracer.

The experimental results support the individual response mechanisms but do not demonstrate automated integration between Python and the simulated network.

## 3. Countermeasure Repeatability Evaluation

To evaluate the consistency of the implemented security controls, several network communication experiments were repeated in Cisco Packet Tracer using the same configurations.

**Before ACL Enforcement:** The Rogue Device (`192.168.10.50`) successfully communicated with the IoT Server (`192.168.30.10`) in both the original baseline test and the repeat test. The original test received three out of four successful ping replies, while the recorded repeat test received four out of four. An initial attempt during the repeat session received one out of four replies before a subsequent attempt succeeded completely. This variation may have been caused by network initialization or address resolution, although the exact cause was not verified.

**After ACL Enforcement:** The Rogue Device received zero successful ping replies in both the original and repeated tests, demonstrating consistent blocking of the tested unauthorized ICMP communication.

**Authorized Communication:** The Motion Sensor (`192.168.10.11`) successfully established a TCP connection with the IoT Server (`192.168.30.10`) on port 80. The connection was also observed to succeed during a repeat test, although supporting screenshots from the second run were not saved.

**Quarantine Enforcement:** After the Rogue Device was moved into VLAN 99, both the original and repeated ping tests resulted in zero successful replies. The `QUARANTINE-POLICY` ACL recorded four deny-rule matches during the original test and eight cumulative matches after the retest.

### Evaluation Summary

The results demonstrate that the tested access-control and quarantine mechanisms consistently prevented the specified unauthorized ICMP communication while permitting the tested authorized TCP connection.

However, these findings are limited to the specific devices, traffic types, and configurations evaluated. The experiments do not establish that every unauthorized protocol is blocked, that complete HTTP application transactions succeed, or that automated trust-based responses and alerts are functioning.

Subsequent scenario-response integration and controlled restoration experiments are documented in Section 5.
## 4. Week 4: Countermeasure Implementation and Restoration Testing

### 4.1 Restriction Testing

To evaluate least-privilege access restrictions, the Motion Sensor (`192.168.10.11`) attempted to establish a TCP connection on port 80 with the Video Server (`192.168.30.20`), which was not an authorized destination under the existing `IOT-POLICY` ACL.

During simulation, the packet reached R1-Gateway, where the ACL matched the `deny ip any any` rule. The packet was subsequently denied and dropped.

This result was compared with the previously successful TCP connection between the Motion Sensor and its authorized IoT Server (`192.168.30.10`).

Together, these observations demonstrate that the existing ACL permits the tested authorized communication while restricting access to an unauthorized destination.

**Evidence:** `Restriction_MotionSensor_VideoServer_ACL_Deny.png`

### 4.2 Blocking Testing

Blocking effectiveness was evaluated through previously conducted experiments involving the Rogue Device (`192.168.10.50`) and IoT Server (`192.168.30.10`).

Before ACL enforcement, the Rogue Device successfully communicated with the IoT Server. After ACL enforcement, both the original and repeated ICMP tests resulted in zero successful replies out of four attempts.

These findings demonstrate consistent blocking of the tested unauthorized ICMP communication. No additional ACL configuration changes were required during Week 4.

### 4.3 Isolation Testing

Isolation was evaluated by assigning the Rogue Device's switch port (`SW1 Fa0/4`) to quarantine VLAN 99 and configuring the device with IP address `192.168.99.50` and default gateway `192.168.99.1`.

Attempts to reach the IoT Server resulted in zero successful ICMP replies. The router's `QUARANTINE-POLICY` ACL recorded deny-rule matches, increasing from four to eight cumulative matches following repeat testing.

These findings support the effectiveness of the quarantine configuration in blocking the tested routed communication.

### 4.4 Restoration Procedure Testing

A controlled restoration experiment was conducted to evaluate whether a quarantined device could regain network connectivity without automatically receiving unrestricted access to protected resources.

**Initial State:** The Rogue Device was assigned to VLAN 99 with IP address `192.168.99.50` and gateway `192.168.99.1`. A pre-restoration ping to the IoT Server returned zero successful replies.

**Configuration Changes:**

1. Reassigned switch port `SW1 Fa0/4` from VLAN 99 to VLAN 10.
2. Changed the Rogue Device's IP address from `192.168.99.50` to `192.168.10.50`.
3. Changed its default gateway from `192.168.99.1` to `192.168.10.1`.
4. Preserved the existing ACL configurations without modification.

**Post-Restoration Results:**

| Test | Result |
|---|---|
| Rogue Device → R1-Gateway (`192.168.10.1`) | 4/4 successful ICMP replies |
| Rogue Device → IoT Server (`192.168.30.10`) | 0/4 successful ICMP replies |

The results demonstrate that the Rogue Device regained connectivity to its original VLAN 10 gateway while remaining unable to communicate with the IoT Server through the tested ICMP protocol.

This supports the principle that restoring network connectivity does not automatically grant unrestricted access to protected resources.

**Evidence:**
- `Restoration_Gateway_Ping_Success.png`
- `Restoration_IoT_Server_Access_Denied.png`
- `Restoration_Test.pkt`

### 4.5 Limitations

The countermeasures were implemented and evaluated using static ACL configurations and manual VLAN reassignment in Cisco Packet Tracer.

Although the experiments demonstrated destination-specific restriction, unauthorized ICMP blocking, quarantine enforcement, and restored gateway connectivity, they did not verify automated trust-score calculations, automated alerts, identity verification, or remediation-based restoration approval.

The restoration procedure simulated administrator authorization rather than implementing an automated Zero-Trust decision process. Additional integration and testing would be necessary to validate these mechanisms.

## 5. Week 5: Integrated Countermeasure Evaluation

### 5.1 Week 5: Isolation Verification Across Protected Servers

To further evaluate the effectiveness of VLAN-based isolation, the quarantined Rogue Device (`192.168.99.50`) was tested against the Video Server (`192.168.30.20`) using ICMP ping requests.

The device remained assigned to VLAN 99 through switch port Fa0/4, and the `QUARANTINE-POLICY` ACL remained applied inbound on router subinterface `G0/0.99`. No configuration changes were required.

The Video Server test resulted in 0/4 successful replies (100% packet loss). The router's quarantine ACL also displayed four cumulative matches for the `deny ip any any` rule.

Together with the earlier IoT Server isolation test, these findings demonstrate that the quarantined Rogue Device could not successfully communicate with either protected server using the tested ICMP traffic.

The results support the effectiveness of the configured quarantine controls for these routed communication attempts. However, they do not establish isolation effectiveness for every protocol or all possible destinations.

### 5.2 Week 5: Scenario-Response Integration

The three required suspicious scenarios were evaluated using the team's documented authorization policies, Python trust-scoring implementation, and Cisco Packet Tracer experiments.

| Required Scenario | Trust Score | Classification | Recommended Response | Observed Network Response |
|---|---:|---|---|---|
| Unknown device requests access | -8 | Untrusted | Block and recommend isolation | Rogue Device communication with the IoT Server was blocked by the ACL. Subsequent VLAN 99 isolation prevented tested ICMP communication with both protected servers. |
| Known device requests an unauthorized destination | -1 | Untrusted | Block and recommend isolation | Motion Sensor communication with the unauthorized Video Server was denied by the existing `IOT-POLICY` ACL. |
| Known device changes from normal to abnormal behavior | +1 | Suspicious | Restrict access and investigate | Carina's Motion Sensor experiment demonstrated increased traffic frequency followed by manual application of a device-specific deny rule. |

Carina's behavioral-transition experiment increased the Motion Sensor's configured TCP transmission frequency from one transmission every 30 seconds to one every 0.5 seconds. The existing destination-based ACL continued permitting authorized traffic until an additional device-specific deny rule was applied.

This demonstrates a limitation of static access controls: authorized traffic can exhibit abnormal behavior without violating destination or service permissions.

Although the Python system recommends restriction and investigation for suspicious devices, the network response used in the behavioral-transition experiment was broader, blocking routed traffic from the affected device. This difference is acknowledged as a limitation of the implemented response.

The results collectively demonstrate the relationship between identity verification, authorization, behavioral observations, trust classification, and countermeasure selection. However, Python scoring and Packet Tracer enforcement were evaluated separately, with manual coordination between the components rather than automatic enforcement.

### 5.3 Integrated Restoration Approval Evaluation

An integrated restoration experiment was conducted using the Motion Sensor (`192.168.10.11`) to evaluate whether a previously blocked, registered device could regain authorized access after satisfying the required restoration conditions.

A temporary ACL named `RESTORATION-TEST` was created and applied inbound on router subinterface `GigabitEthernet0/0.10`. This ACL included a device-specific deny rule that prevented the Motion Sensor from accessing its normally authorized IoT Server.

The Python restoration function was evaluated using two predefined sets of conditions.

| Restoration Condition | Denial Test | Approval Test |
|---|---|---|
| Registered device | True | True |
| Authorized communication | True | True |
| Normal behavior | False | True |
| Trust classification | Suspicious | Trusted |
| Expected approval | False | True |
| Actual approval | False | True |
| Evaluation result | Pass | Pass |

When the Motion Sensor did not satisfy the behavior and trust classification requirements, the Python function denied restoration approval, and the temporary blocking policy was maintained.

When all required conditions were satisfied, the Python function approved restoration. The original `IOT-POLICY` ACL was then manually reapplied to the router subinterface.

#### Network Verification Results

| Experimental Stage | Communication Tested | Observed Result |
|---|---|---|
| Before restoration | Motion Sensor → IoT Server, TCP/80 | Denied and dropped |
| After restoration | Motion Sensor → IoT Server, TCP/80 | TCP connection established |
| After restoration | Motion Sensor → Video Server, TCP/80 | Denied and dropped |

All three network verification outcomes matched the expected results. Both Python restoration approval tests also produced their expected decisions.

These findings demonstrate that authorized communication can be restored while existing least-privilege restrictions remain enforced.

However, the restoration conditions were manually supplied to the Python function, and the resulting approval decision was manually enforced in Cisco Packet Tracer. Automated behavior verification, identity authentication, and direct communication between Python and the router were not implemented.

## 6. Consolidated Experimental Results

The overall evaluation combines the team's baseline and protected network experiments, individual countermeasure tests, behavioral-transition experiments, and Python restoration approval tests.

### 6.1 Baseline and Protected Network Comparison

Carina's network evaluation provided a controlled comparison between communication before and after ACL enforcement.

| Evaluation Category | Before ACL | After ACL | Effectiveness |
|---|---|---|---|
| Authorized communication | 4/4 successful | 4/4 successful | 100% legitimate communication allowance |
| Unknown device access attempts | 4/4 successful | 4/4 blocked | 100% blocking |
| Unauthorized destination or service attempts | 4/4 successful | 4/4 blocked | 100% blocking |

Across the eight targeted unauthorized communication tests, all eight succeeded before ACL enforcement and all eight were blocked afterward. All four tested authorized communication scenarios remained successful following ACL enforcement.

These results demonstrate that the configured ACLs effectively enforced the tested destination and service authorization policies without preventing the four tested legitimate communication scenarios.

### 6.2 Countermeasure Effectiveness

Additional countermeasure experiments evaluated restriction, blocking, isolation, repeatability, and controlled restoration.

| Evaluation | Observed Result |
|---|---|
| Rogue Device baseline connectivity | 7/8 successful replies across the two recorded baseline runs |
| Rogue Device blocking after ACL enforcement | 0/8 successful replies across two runs |
| Authorized Motion Sensor TCP connectivity | 2/2 successful connection tests |
| Quarantine isolation across both protected servers | 0/8 successful replies across the selected recorded tests |
| Destination-specific restriction | Unauthorized TCP connection attempt denied |
| Rogue Device gateway connectivity after VLAN restoration | 4/4 successful replies |
| Rogue Device protected server access after VLAN restoration | 0/4 successful replies |
| Motion Sensor temporary blocking | Authorized TCP connection attempt denied |
| Motion Sensor controlled restoration | Authorized TCP connection established |
| Unauthorized access following Motion Sensor restoration | Connection attempt denied |
| Python restoration approval evaluation | 2/2 expected decisions |

The countermeasure experiments support the effectiveness and repeatability of the implemented security mechanisms within the evaluated scenarios.

These results are reported separately from the team's baseline and protected network comparison because some experiments evaluate overlapping scenarios and use different measurement units.

### 6.3 Overall Findings

The experimental results demonstrate that the implemented Zero-Trust-inspired security framework can:

- Permit tested authorized communication while denying prohibited destinations and services.
- Block tested unauthorized communication originating from an unknown device.
- Isolate a device from both protected servers through VLAN reassignment and quarantine ACL enforcement.
- Temporarily block a registered device exhibiting simulated abnormal behavior.
- Evaluate predefined trust classifications and recommend appropriate countermeasures.
- Approve or deny restoration based on predefined verification conditions.
- Restore authorized communication without removing existing least-privilege restrictions.

The combination of Python-based decision logic and manually enforced network controls demonstrates a proof of concept for trust-based countermeasure selection and controlled access restoration.

## 7. Final Limitations and Long-Term Security Recommendations

### 7.1 Experimental Limitations

Although the implemented security controls achieved their expected outcomes across the targeted experiments, several limitations were identified.

- **Same-VLAN communication:** Router-based ACLs did not prevent all communication between devices within the same VLAN.
- **Gateway accessibility:** The Rogue Device could still communicate with the VLAN 10 gateway under the existing policy.
- **Policy coverage:** The ZT-Controller retained ICMP connectivity to the IoT Server, demonstrating that the evaluated policies did not restrict every network segment.
- **Behavioral detection:** Static destination-based ACLs continued permitting authorized traffic even when the Motion Sensor's transmission frequency increased.
- **Manual enforcement:** Python-generated classifications and restoration decisions required manual ACL changes or VLAN reassignment.
- **Identity verification:** Device registration and authorization were represented through predefined information rather than cryptographic device authentication.
- **Simulation limitations:** Experiments were conducted in Cisco Packet Tracer rather than a production IoT environment.
- **Protocol coverage:** Successful TCP connection establishment did not independently verify complete HTTP application-layer transactions.

Consequently, the observed 100% blocking effectiveness applies specifically to the eight targeted unauthorized communication tests and should not be interpreted as complete protection against every possible network threat.

### 7.2 Implemented Measures and Future Recommendations

| Implemented Security Measure | Future Recommendation |
|---|---|
| VLAN-based network segmentation | Implement finer-grained segmentation and same-VLAN access controls |
| Destination- and service-specific ACLs | Implement dynamically updated least-privilege policies |
| VLAN 99 quarantine | Automate device isolation following verified security decisions |
| Python-based trust scoring | Integrate continuous network monitoring and dynamic trust reevaluation |
| Predefined device registration and authorization information | Implement certificate-based device authentication |
| Manual device-specific blocking | Integrate automated policy enforcement with network infrastructure |
| Python restoration approval and manual ACL restoration | Implement automated verification and controlled restoration workflows |
| Experimental evidence and test documentation | Implement centralized logging, monitoring, and automated security alerts |

The implemented measures provide a foundation for Zero-Trust security within the simulated IoT network. Future development should focus on integrating the individual components into a continuously monitored and dynamically enforced security framework.

### 7.3 Long-Term Security Maintenance Plan

Maintaining Zero-Trust security requires ongoing evaluation of device identities, authorization policies, network behavior, and implemented security controls. Although the current implementation operates within a simulated environment, the following maintenance procedures are recommended for sustaining and improving its security over time.

| Maintenance Activity | Recommended Frequency | Purpose |
|---|---|---|
| Device inventory and authorization review | Monthly and whenever devices are added or removed | Ensure that only approved devices retain authorized access. |
| ACL and VLAN configuration review | Monthly and after configuration changes | Identify unnecessary permissions and maintain least-privilege access. |
| Network behavior monitoring | Continuous | Identify abnormal communication patterns and potential security violations. |
| Trust-score reevaluation | Upon suspicious activity or changes in device status | Ensure that access decisions reflect current security conditions. |
| Countermeasure effectiveness testing | Quarterly and after major configuration changes | Verify that restriction, blocking, and isolation remain effective. |
| Restoration verification | Every restoration attempt | Prevent premature restoration of access to untrusted devices. |
| Firmware and security updates | Monthly review and as critical updates become available | Reduce exposure to known device vulnerabilities. |
| Configuration backups and documentation | After configuration changes | Support recovery, accountability, and consistent security enforcement. |

These maintenance activities are proposed long-term operational procedures rather than automated capabilities implemented in the current simulation.

The existing VLAN configurations, ACL policies, Python trust-scoring logic, and documented restoration procedures provide a foundation for these activities. Future development should prioritize continuous monitoring, automated trust reevaluation, centralized logging, and dynamic enforcement of security decisions.

## 8. Conclusion

The experimental evaluation demonstrated that network segmentation, least-privilege ACLs, quarantine mechanisms, trust scoring, and controlled restoration can collectively support Zero-Trust security principles in a simulated IoT environment.

The targeted unauthorized communication tests achieved a 100% blocking rate following ACL enforcement, while all four tested authorized communication scenarios remained successful. Additional experiments demonstrated consistent blocking, isolation from protected servers, and restoration of authorized connectivity without granting unrestricted access.

Although automated integration between trust evaluation and network enforcement remains a future development objective, the project successfully demonstrates the feasibility of the evaluated countermeasure mechanisms and provides a foundation for further development of adaptive Zero-Trust security in IoT networks.
