# auth.py
 
from fastapi import Security, HTTPException, status
from fastapi.security import APIKeyHeader
 
# Define where to look for the API key (in request headers)
API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)
 
# Our list of valid API keys
VALID_API_KEYS = {
    "sk-student-key-001": "student_user",
    "sk-admin-key-999": "admin_user",
    "sk-test-key-abc": "test_user"
}
 
 
def get_api_key(api_key: str = Security(API_KEY_HEADER)):
    """
    Dependency function that validates the API key.
    FastAPI will automatically call this for any endpoint that requires it.
    """
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="❌ No API key provided. Add 'X-API-Key' to your request headers.",
            headers={"WWW-Authenticate": "ApiKey"}
        )
 
    if api_key not in VALID_API_KEYS:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="❌ Invalid API key. Access denied.",
        )
 
    return VALID_API_KEYS[api_key]
    """
    Dependency function that validates the API key.
    FastAPI will automatically call this for any endpoint that requires it.
    """
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="❌ No API key provided. Add 'X-API-Key' to your request headers.",
            headers={"WWW-Authenticate": "ApiKey"}
        )
 
    if api_key not in VALID_API_KEYS:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="❌ Invalid API key. Access denied.",
        )
 
    return VALID_API_KEYS[api_key]
