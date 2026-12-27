from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.exceptions import DBMSException, ResourceNotFoundException, DuplicateResourceException, BusinessRuleViolationException, InvalidCredentialsException, AuthenticationException, AuthorizationException
from app.modules.users.router import router as users_router
from app.modules.assignments.router import router as assignments_router
from app.modules.accounts.router import router as accounts_router
from app.modules.auth.router import router as auth_router
from app.modules.users.models import Role, User, Assignment
from app.modules.accounts.models import Account
from app.modules.transactions.models import Transaction, Deposit, Withdrawal, Transfer
from app.modules.audit.models import AuditLog
from app.modules.transactions.router import router as transactions_router
from app.modules.assistant.router import router as assistant_router

app = FastAPI(
    title="Digital Banking Management System",
    description="REST API for managing banking operations.",
    version="0.1.0",
)

app.include_router(users_router)
app.include_router(assignments_router)
app.include_router(accounts_router)
app.include_router(auth_router)
app.include_router(transactions_router)
app.include_router(assistant_router)

@app.exception_handler(ResourceNotFoundException)
async def resource_not_found_handler(
    request: Request,
    exc: ResourceNotFoundException,
):
    return JSONResponse(
        status_code=404,
        content={"detail": exc.message},
    )


@app.exception_handler(DuplicateResourceException)
async def duplicate_resource_handler(
    request: Request,
    exc: DuplicateResourceException,
):
    return JSONResponse(
        status_code=409,
        content={"detail": exc.message},
    )


@app.exception_handler(DBMSException)
async def dbms_exception_handler(
    request: Request,
    exc: DBMSException,
):
    return JSONResponse(
        status_code=400,
        content={"detail": exc.message},
    )


@app.exception_handler(BusinessRuleViolationException)
async def business_rule_violation_handler(
    request: Request,
    exc: BusinessRuleViolationException,
):
    return JSONResponse(
        status_code=422,
        content={"detail": exc.message},
    )


@app.exception_handler(InvalidCredentialsException)
async def invalid_credentials_handler(
    request: Request,
    exc: InvalidCredentialsException,
):
    return JSONResponse(
        status_code=401,
        content={"detail": exc.message},
        headers={"WWW-Authenticate": "Bearer"},
    )


@app.exception_handler(AuthenticationException)
async def authentication_exception_handler(
    request: Request,
    exc: AuthenticationException,
):
    return JSONResponse(
        status_code=401,
        content={"detail": exc.message},
        headers={"WWW-Authenticate": "Bearer"},
    )


@app.exception_handler(AuthorizationException)
async def authorization_exception_handler(
    request: Request,
    exc: AuthorizationException,
):
    return JSONResponse(
        status_code=403,
        content={"detail": exc.message},
    )


# @app.get("/health", tags=["Health"])
# def health_check():
#     return {"status": "ok"}


# @app.get("/health/database", tags=["Health"])
# def database_health_check(db: Session = Depends(get_db)):
#     db.execute(text("SELECT 1"))

#     return {"database": "connected"}


'''
- 200 OK: The request succeeded.
- 201 Created: A resource was successfully created.
- 204 No Content: The request succeeded, but there's no response body.
- 400 Bad Request: The request is invalid.
- 404 Not Found: The requested resource doesn't exist.
- 422 Unprocessable Entity: The request data failed validation.
- 500 Internal Server Error: Something unexpected happened on the server.
'''