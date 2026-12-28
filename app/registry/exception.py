from app.core.exception_handler import(
    app_exception_handler,
    http_exception_handler,
    request_validation_exception_handler,
    response_validation_exception_handler,
    unhandled_exception_handler
)
from app.core.exception import AppException
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.exceptions import RequestValidationError, ResponseValidationError
from fastapi import FastAPI


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppException, app_exception_handler) 
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)  
    app.add_exception_handler(RequestValidationError, request_validation_exception_handler)  
    app.add_exception_handler(ResponseValidationError, response_validation_exception_handler)  
    app.add_exception_handler(Exception, unhandled_exception_handler)