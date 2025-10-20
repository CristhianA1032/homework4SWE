import time
import functools

def timestamp(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(time.ctime())

        return func(*args, **kwargs)
        
    return wrapper