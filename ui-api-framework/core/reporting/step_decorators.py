from __future__ import annotations

from functools import wraps
from inspect import signature

try:
    import allure
except Exception:  # pragma: no cover - optional dependency
    allure = None


def bdd_step(template: str):
    def decorator(func):
        if not allure:
            return func

        @wraps(func)
        def wrapper(*args, **kwargs):
            bound = signature(func).bind_partial(*args, **kwargs)
            bound.apply_defaults()
            step_text = template.format(**bound.arguments)
            with allure.step(step_text):
                return func(*args, **kwargs)

        return wrapper

    return decorator
