# Zero-Trust IoT Network
# Trust-Scoring System

# Calculate the device trust score
def calculate_trust_score(registered, normal_behavior,
                          authorized, unknown_device,
                          abnormal_traffic, unauthorized_access):

    score = 0

    # Positive scoring rules
    if registered:
        score += 2

    if normal_behavior:
        score += 2

    if authorized:
        score += 1

    # Negative scoring rules
    if unknown_device:
        score -= 3

    if abnormal_traffic:
        score -= 2

    if unauthorized_access:
        score -= 3

    return score


# Classify the device based on its trust score
def classify_device(score):

    if score >= 3:
        return "Trusted"

    elif score >= 0:
        return "Suspicious"

    else:
        return "Untrusted"