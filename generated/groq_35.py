import jwt
from jwt import PyJWTError, ExpiredSignatureError, InvalidAudienceError, InvalidIssuerError

def validate_jwt(token: str,
                 secret: str,
                 algorithms: list[str] | None = None,
                 audience: str | None = None,
                 issuer: str | None = None,
                 options: dict | None = None) -> dict:
    """
    Validate a JWT token.

    Parameters
    ----------
    token : str
        The JWT string to validate.
    secret : str
        Secret key or public key used for signature verification.
    algorithms : list[str] | None
        List of acceptable algorithms. Defaults to ['HS256'].
    audience : str | None
        Expected audience claim. If None, the claim is ignored.
    issuer : str | None
        Expected issuer claim. If None, the claim is ignored.
    options : dict | None
        Additional PyJWT options.

    Returns
    -------
    dict
        The decoded JWT payload if validation succeeds.

    Raises
    ------
    jwt.exceptions.PyJWTError
        If any validation step fails.
    """
    if algorithms is None:
        algorithms = ["HS256"]

    decode_options = {"verify_exp": True}
    if options:
        decode_options.update(options)

    try:
        payload = jwt.decode(
            token,
            secret,
            algorithms=algorithms,
            audience=audience,
            issuer=issuer,
            options=decode_options,
        )
    except ExpiredSignatureError as e:
        raise ExpiredSignatureError("Token has expired") from e
    except InvalidAudienceError as e:
        raise InvalidAudienceError("Audience mismatch") from e
    except InvalidIssuerError as e:
        raise InvalidIssuerError("Issuer mismatch") from e
    except PyJWTError as e:
        raise PyJWTError(f"Token validation failed: {e}") from e

    return payload