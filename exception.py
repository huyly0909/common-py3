from typing import Iterable, Union

ExceptionDetailType = Union[str, Iterable, dict]


class BaseError(Exception):
    def __init__(
        self, status_code: int, message: str, detail: ExceptionDetailType = None
    ):
        self.status_code = status_code
        self.message = message
        self.detail = detail


class InvalidParameterInput(BaseError):
    def __init__(self, details: dict[str, list[str]]):
        super().__init__(
            status_code=400, message="Invalid Parameter Value", detail=details
        )


class InvalidValueException(BaseError):
    def __init__(self, field: str, value: str):
        super().__init__(
            status_code=400,
            message="Invalid Value",
            detail={"field": field, "value": value},
        )


class MissingParameterException(BaseError):

    def __init__(self, *params: str):
        super().__init__(status_code=400, message="Missing Parameters", detail=params)


class EmptyResultException(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=400, message="Empty Result", detail=detail)


class TimeoutException(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=408, message="TimeOut", detail=detail)


class MaxRetryException(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=408, message="Empty Result", detail=detail)


class SubmitTaskFailedException(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=400, message="Submit Task Failed", detail=detail)


class NotSupportedException(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=400, message="Not Supported", detail=detail)


class NotFoundException(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=404, message="Not Found", detail=detail)


class BadRequest(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=404, message="Bad Request", detail=detail)


class InternalServerError(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(
            status_code=500, message="Internal Server Error", detail=detail
        )


class ParseFailedError(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=500, message="Parse Failed Error", detail=detail)


class InvalidFile(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=400, message="Invalid file", detail=detail)


class RequiredFile(BaseError):
    def __init__(self, detail: ExceptionDetailType = None):
        super().__init__(status_code=400, message="File is required", detail=detail)
