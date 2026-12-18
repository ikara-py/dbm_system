from abc import ABC, abstractmethod
from app.modules.assignments.schemas import AssignmentCreate, AssignmentResponse


class AssignmentService(ABC):

    @abstractmethod
    def assign_client(self, assignment_data: AssignmentCreate) -> AssignmentResponse:
        pass

    @abstractmethod
    def reassign_client(self, assignment_data: AssignmentCreate) -> AssignmentResponse:
        pass

    @abstractmethod
    def get_client_assignment(self, client_id: int) -> AssignmentResponse:
        pass

    @abstractmethod
    def get_client_assignment_history(self, client_id: int) -> list[AssignmentResponse]:
        pass