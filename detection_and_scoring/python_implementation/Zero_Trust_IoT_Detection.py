# Zero-Trust IoT Network
# Main Program

from behavior_detection import detect_behavior

print("Zero-Trust IoT Detection System")
print("========================================")

# Test 1: Normal device communication
print("\nTest 1: Normal Motion Sensor Communication")

detect_behavior(
    "192.168.10.11",
    "192.168.30.10",
    "TCP",
    80,
    False
)

# Test 2: Abnormal traffic
print("\nTest 2: Suspicious Motion Sensor Behavior")

detect_behavior(
    "192.168.10.11",
    "192.168.30.10",
    "TCP",
    80,
    True
)

# Test 3: Unauthorized destination
print("\nTest 3: Unauthorized Destination")

detect_behavior(
    "192.168.10.11",
    "192.168.30.20",
    "TCP",
    80,
    False
)

# Test 4: Rogue device
print("\nTest 4: Rogue Device Communication")

detect_behavior(
    "192.168.10.50",
    "192.168.30.10",
    "ICMP",
    None,
    True
)

# Test 5: Access restoration
from countermeasures import can_restore_access
from device_registry import is_registered, is_authorized

print("\nTest 5: Motion Sensor Access Restoration")

source_ip = "192.168.10.11"
destination_ip = "192.168.30.10"
protocol = "TCP"
port = 80
abnormal_traffic = False

score, classification = detect_behavior(
    source_ip,
    destination_ip,
    protocol,
    port,
    abnormal_traffic
)

registered = is_registered(source_ip)
authorized = is_authorized(
    source_ip, destination_ip, protocol, port
)

normal_behavior = registered and authorized and not abnormal_traffic

if can_restore_access(registered, authorized,
                      normal_behavior, classification):
    print("Access Restoration: Approved")
else:
    print("Access Restoration: Denied")

print("\nAll detection tests completed.")