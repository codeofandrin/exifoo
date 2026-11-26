"""
Copyright (c) codeofandrin

This source code is licensed under the MIT license found in the
LICENSE file in the root directory of this source tree.
"""

import os
import json
import pathlib
from typing import List, Optional
from contextlib import asynccontextmanager

import sentry_sdk
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from starlette.exceptions import HTTPException as StarletteHTTPException

from .metadata import rename_files
from .errors import (
    catch_exceptions_middleware,
    APIException,
    APIExceptionDetail,
    APIErrorType,
)
from .utils import setup_logging, log_rename
from .types import DateOptionsType, TimeOptionsType
from .constants import Path

IS_DEV = bool(os.getenv("IS_DEV", False))

if not IS_DEV:
    sentry_sdk.init(
        dsn=os.getenv("SENTRY_DSN"),
        # Set traces_sample_rate to 1.0 to capture 100%
        # of transactions for tracing.
        traces_sample_rate=1.0,
        _experiments={
            # Set continuous_profiling_auto_start to True
            # to automatically start the profiler on when
            # possible.
            "continuous_profiling_auto_start": True,
        },
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    # setup logging on startup
    setup_logging()
    yield


app = FastAPI(lifespan=lifespan)
app.middleware("http")(catch_exceptions_middleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(status_code=exc.status_code, content=exc.detail)


class RenamePayload(BaseModel):
    paths: List[str]
    date_options: DateOptionsType
    time_options: Optional[TimeOptionsType]
    custom_text: str


@app.get("/health")
async def health():
    return JSONResponse(content={"msg": "Successful"}, status_code=200)


@app.post("/rename")
async def rename(payload: RenamePayload):
    result = rename_files(
        paths=payload.paths,
        date_options=payload.date_options,
        time_options=payload.time_options,
        custom_text=payload.custom_text,
    )
    return JSONResponse(
        content={
            "msg": "Successful",
            "result": [
                {
                    "path": status.path,
                    "is_success": status.is_success,
                    "error_type": status.error_type.value if status.error_type is not None else None,
                }
                for status in result
            ],
        },
        status_code=200,
    )


@app.get("/rename-history")
async def get_rename_history():
    expanded_path = os.path.expanduser(Path.rename_history)
    if os.path.exists(expanded_path):
        with open(expanded_path, "r") as f_renames:
            data = json.load(f_renames)
    else:
        data = []

    return JSONResponse(content={"msg": "Successful", "rename_history": data})


class RevertRenamePayload(BaseModel):
    file_path: str
    before_filename: str


@app.post("/rename-history/revert")
async def revert_rename(payload: RevertRenamePayload):
    file_path = pathlib.Path(payload.file_path)
    before_filename = payload.before_filename

    new_path = file_path.parent / before_filename

    try:
        if os.path.isfile(new_path):
            raise FileExistsError

        os.rename(file_path, new_path)

    except FileNotFoundError:
        raise APIException(
            status_code=400,
            error_code=APIErrorType.not_found,
            msg="File not found",
            detail=APIExceptionDetail(msg="The requested file could not be found", item=""),
        )

    except FileExistsError:
        raise APIException(
            status_code=400,
            error_code=APIErrorType.already_exists,
            msg="File already exists",
            detail=APIExceptionDetail(msg="The requested file already exists", item=""),
        )

    except PermissionError:
        raise APIException(
            status_code=400,
            error_code=APIErrorType.no_permission,
            msg="No permission",
            detail=APIExceptionDetail(msg="No permission to rename requested file", item=""),
        )

    log_rename([{"before": str(file_path), "after": str(new_path)}])

    return JSONResponse(content={"msg": "Successful"})
