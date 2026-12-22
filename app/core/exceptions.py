class DBMSException(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class ResourceNotFoundException(DBMSException):
    pass


class DuplicateResourceException(DBMSException):
    pass


class BusinessRuleViolationException(DBMSException):
    pass


class InvalidCredentialsException(DBMSException):
    pass


class AuthenticationException(DBMSException):
    pass


class AuthorizationException(DBMSException):
    pass