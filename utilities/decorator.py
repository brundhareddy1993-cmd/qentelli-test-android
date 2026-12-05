from urllib import request
import pytest
from functools import wraps
from typing import Any, Callable
import pytest

def platform_dependency(android: Any, ios: Any) -> Callable[[Callable[..., Any]], Callable[..., Any]]: #return type is function
    """Decorator that returns `android` or `ios` based on the `--platform` pytest option."""

    def decorator(func) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            platform = request.config.getoption("--platform")
            if platform == "android":
                return android
            if platform == "ios":
                return ios
            raise ValueError(f"Unsupported platform: {platform}")
        return wrapper
    return decorator
