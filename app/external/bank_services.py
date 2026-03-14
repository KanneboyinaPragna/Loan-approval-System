import random

def kyc_service():

    if random.random() < 0.2:
        raise Exception("KYC service failure")

    return True


def credit_service():

    if random.random() < 0.3:
        raise Exception("Credit bureau unavailable")

    return True