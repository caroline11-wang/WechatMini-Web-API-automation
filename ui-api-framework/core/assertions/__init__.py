def assert_true(condition: bool, message: str = "Assertion failed") -> None:
    if not condition:
        raise AssertionError(message)
