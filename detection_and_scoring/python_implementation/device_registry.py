# Zero-Trust IoT Network
# Device Registry and Authorization

# Approved IoT devices
devices = {
    "192.168.10.11": {
        "name": "Motion Sensor",
        "destination": "192.168.30.10",
        "protocol": "TCP",
        "port": 80
    },

    "192.168.10.12": {
        "name": "Smart Camera",
        "destination": "192.168.30.20",
        "protocol": "TCP",
        "port": 80
    },

    "192.168.10.13": {
        "name": "Thermostat",
        "destination": "192.168.30.10",
        "protocol": "TCP",
        "port": 80
    },

    "192.168.10.14": {
        "name": "Door Lock",
        "destination": "192.168.30.10",
        "protocol": "TCP",
        "port": 80
    }
}


# Check if a device is registered
def is_registered(source_ip):
    return source_ip in devices


# Get the device name
def get_device_name(source_ip):
    if is_registered(source_ip):
        return devices[source_ip]["name"]

    return "Unknown Device"


# Check if communication is authorized
def is_authorized(source_ip, destination_ip, protocol, port):
    if not is_registered(source_ip):
        return False

    device = devices[source_ip]

    return (
        device["destination"] == destination_ip
        and device["protocol"] == protocol.upper()
        and device["port"] == port
    )