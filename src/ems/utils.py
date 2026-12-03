from typing import Any, Callable
from datetime import datetime

def standardized_output(func: Callable[..., Any]):
    def myinner(*args: Any, **kwargs: Any):
        to_be_returned: Any = func(*args, **kwargs)
        return to_be_returned if not isinstance(to_be_returned, float) else round(to_be_returned, 2)
    return myinner

def call_logger(func: Callable[..., Any]):
    def myinner(*args: Any, **kwargs: Any):
        print(f"[{datetime.now().strftime(r"%H:%M:%S")}] in {func.__code__.co_filename}: func call '{func.__name__}'")
        return func(*args, **kwargs)
    return myinner