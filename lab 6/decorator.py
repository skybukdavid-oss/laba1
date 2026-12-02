def convert_to_strings(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return [str(x) for x in result]
    return wrapper