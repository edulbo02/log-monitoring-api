VALID_TOKENS = {
"token_service_1": "Service 1",
"token_service_2": "Service 2",
"token_service_3": "Service 3"
}

def verify_token(auth_header):
    if not auth_header:
        return False


    try:
        token = auth_header.split(" ")[1]
        return token in VALID_TOKENS
    except IndexError:
        return False

