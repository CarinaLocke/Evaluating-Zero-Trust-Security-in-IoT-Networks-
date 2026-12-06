# Zero-Trust IoT Network
# Countermeasure Response System

def recommend_response(classification):

    if classification == "Trusted":
        return "Allow authorized communication"

    elif classification == "Suspicious":
        return "Restrict access and investigate"

    elif classification == "Untrusted":
        return "Block access and recommend isolation"

    else:
        return "Deny access until verified"


# Check if access can be restored
def can_restore_access(registered, authorized,
                       normal_behavior, classification):

    if (registered and authorized
            and normal_behavior
            and classification == "Trusted"):

        return True

    return False