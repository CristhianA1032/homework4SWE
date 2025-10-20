import functools

def allcaps(func):
    @functools.wraps(func)
    def wrapper():
        
        result = func()
        
        if isinstance(result, str):
            return result.upper()
        return result
        
    return wrapper
