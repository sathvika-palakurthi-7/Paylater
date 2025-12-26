from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from authentication.jwt_handler import SECRET_KEY, ALGORITHM

bearer_scheme = HTTPBearer()


def get_current_user(
    auth: HTTPAuthorizationCredentials = Depends(bearer_scheme)
):
    token = auth.credentials   # step 1: get token

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])  # step 2
        username = payload.get("sub")   # step 3

        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return username   # step 4: allow access

    except JWTError:
        raise HTTPException(status_code=401, detail="Token expired or invalid")
