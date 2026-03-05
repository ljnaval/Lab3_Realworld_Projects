import functools

def monitor(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper

def play_count_stream(limit):
    """Generator yielding squared even numbers."""
    for i in range(limit + 1):
        if i % 2 == 0:
            yield i ** 2