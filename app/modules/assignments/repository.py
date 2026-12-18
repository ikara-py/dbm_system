from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.modules.users.models import Assignment, User


class AssignmentRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, assignment: Assignment) -> Assignment:
        self.db.add(assignment)
        self.db.flush()
        self.db.refresh(assignment)
        return assignment

    def get_current_by_client_id(self, client_id: int) -> Assignment | None:
        statement = select(Assignment).where(
            Assignment.client_id == client_id,
            Assignment.ended_at.is_(None),
        )
        return self.db.scalar(statement)

    def get_by_id(self, assignment_id: int) -> Assignment | None:
        return self.db.get(Assignment, assignment_id)

    def get_history_by_client_id(self, client_id: int) -> list[Assignment]:
        statement = (
            select(Assignment)
            .where(Assignment.client_id == client_id)
            .order_by(Assignment.assigned_at.desc())
        )
        return list(self.db.scalars(statement).all())

    def end_assignment(self, assignment: Assignment) -> Assignment:
        assignment.ended_at = datetime.now(timezone.utc)
        self.db.flush()
        return assignment
    
    def get_user_by_id(self, user_id: int) -> User | None:
        return self.db.get(User, user_id)