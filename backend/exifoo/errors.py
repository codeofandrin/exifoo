"""
Copyright (c) codeofandrin

This source code is licensed under the MIT license found in the
LICENSE file in the root directory of this source tree.
"""

import logging
from typing import Optional, Dict, TypedDict

import fastapi
from fastapi.responses import JSONResponse

from .enums import APIErrorType

logger = logging.getLogger("uvicorn.error")


class APIExceptionDetail(TypedDict):
    msg: Optional[str]
    item: str


class APIException(fastapi.HTTPException):

    def __init__(
        self,
        *,
        status_code: int,
        error_code: APIErrorType,
        msg: str,
        detail: APIExceptionDetail,
        headers: Optional[Dict[str, str]] = None,
    ):
        d = {"code": error_code.value, "msg": msg, "detail": detail}
        super().__init__(status_code=status_code, detail=d, headers=headers)


class FileBadCharacter(Exception):
    pass


async def catch_exceptions_middleware(request, call_next):
    try:
        return await call_next(request)
    except Exception:
        logger.exception("Unexpected error occurred")
        return JSONResponse(content={"msg": "Internal Server Error"}, status_code=500)
