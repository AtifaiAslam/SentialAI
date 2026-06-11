from sentinelai.core.security import create_access_token


def test_create_access_token() -> None:
    token = create_access_token("user-123")
    assert isinstance(token, str)
    assert token.count(".") == 2
