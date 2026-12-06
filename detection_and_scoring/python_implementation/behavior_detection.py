# Zero-Trust IoT Network
# Behavior Detection System

from device_registry import is_registered
from device_registry import get_device_name
from device_registry import is_authorized
from trust_scoring import calculate_trust_score
from trust_scoring import classify_device
from countermeasures import recommend_response


def detect_behavior(source_ip, destination_ip, protocol, port,
                    abnormal_traffic=False):

    # Check device identity
    registered = is_registered(source_ip)
    device_name = get_device_name(source_ip)

    # Check device authorization
    authorized = is_authorized(
        source_ip, destination_ip, protocol, port
    )

    # Determine device behavior
    unknown_device = not registered
    unauthorized_access = not authorized
    normal_behavior = registered and authorized and not abnormal_traffic

    # Calculate trust score
    score = calculate_trust_score(
        registered,
        normal_behavior,
        authorized,
        unknown_device,
        abnormal_traffic,
        unauthorized_access
    )

    # Determine trust classification
    classification = classify_device(score)
    response = recommend_response(classification)

    # Display detection results
    print("----------------------------------------")
    print("Device:", device_name)
    print("Source IP:", source_ip)
    print("Destination IP:", destination_ip)
    print("Protocol:", protocol)
    print("Port:", port)
    print("Registered:", registered)
    print("Authorized:", authorized)
    print("Normal Behavior:", normal_behavior)
    print("Abnormal Traffic:", abnormal_traffic)
    print("Trust Score:", score)
    print("Classification:", classification)
    print("Recommended Response:", response)
    print("----------------------------------------")

    return score, classification