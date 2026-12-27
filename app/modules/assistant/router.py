from fastapi import APIRouter, Depends, HTTPException, status

from app.modules.assistant.schemas import (
    AssistantRequest,
    AssistantResponse,
)
from app.modules.assistant.service_impl import AssistantServiceImpl
from app.modules.auth.dependencies import get_current_user


router = APIRouter(
    prefix="/assistant",
    tags=["Assistant"],
)


@router.post("/ask", response_model=AssistantResponse)
def ask_assistant(
    request: AssistantRequest,
    current_user=Depends(get_current_user),
):
    try:
        service = AssistantServiceImpl()
        answer = service.ask(request.message)

        return AssistantResponse(answer=answer)

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The banking assistant is temporarily unavailable.",
        ) from exc