import functools

def audit_log(func):
    """Decorator that logs start and completion of authorization."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def compute_access_level(control):
    # Formula: CONTROL_NUM * 3 + len(FAVORITE_ARTIST)
    # Note: Using "LIMP BIZKIT" (11 characters including space)
    artist_len = len("LIMP BIZKIT")
    return (control * 3) + artist_len

def validate_access(level, control):
    # Formula: threshold = CONTROL_NUM * 5
    threshold = control * 5
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"