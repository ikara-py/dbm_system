
from fastapi import Depends

from app.modules.auth.dependencies import get_current_user
from app.modules.users.models import User, RoleName
from app.core.exceptions import AuthorizationException


def require_roles(*allowed_roles: RoleName):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role.name not in allowed_roles:
            raise AuthorizationException("You don't have permission to perform this action")

        return current_user

    return role_checker
