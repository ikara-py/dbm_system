from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.modules.users.models import Assignment, User

class AssignmentCreate(BaseModel):
    client_id: int = Field(gt=0)
    manager_id: int = Field(gt=0)


class AssignmentResponse(BaseModel):
    id: int
    client_id: int
    manager_id: int
    assigned_at: datetime
    ended_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


    def get_user_by_id(self, user_id: int) -> User | None:
        return self.db.get(User, user_id)