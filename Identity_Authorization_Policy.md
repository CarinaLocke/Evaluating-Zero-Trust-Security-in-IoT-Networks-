# Identity and authorization policy
Nephie Douyon | Prevention specialist

The simulation uses a registered source-IP inventory, not cryptographic device authentication. VLAN 10 contains IoT devices; VLAN 20 contains the security controller; VLAN 30 contains servers; VLAN 99 is quarantine. Each uses a /24 subnet and gateway .1.

| Device | Source IP | Authorized server | Service |
|---|---|---|---|
| Motion Sensor | 192.168.10.11 | 192.168.30.10 | TCP 80 |
| Smart Camera | 192.168.10.12 | 192.168.30.20 | TCP 80 |
| Thermostat | 192.168.10.13 | 192.168.30.10 | TCP 80 |
| Door Lock | 192.168.10.14 | 192.168.30.10 | TCP 80 |
| Rogue Device | 192.168.10.50 | None | None |

IOT-POLICY is inbound on R1 GigabitEthernet0/0.10. Rules 10–40 allow the specified server flows; rule 60 denies unmatched routed traffic. The original rule 50 permitted ICMP to the gateway from the entire IoT subnet. The individual improvement replaces it with host-specific rules 50–53 for the four approved IPs. QUARANTINE-POLICY denies all routed traffic entering from VLAN 99. The inventory workbook describes the original design; this policy records the subsequent improvement.

Limitations: IP spoofing, same-VLAN communication, and abnormal behavior within approved flows are not addressed by these static ACLs. The security controller is not demonstrated to perform cryptographic authentication or automatic enforcement. Additional monitoring and isolation are recommended.
