from uuid import UUID, uuid4

from app.schemas.student import StudentCreate, StudentRead, StudentUpdate


class StudentNotFoundError(KeyError):
    """Запис студента не знайдено."""


class DuplicateEmailError(ValueError):
    """Електронна адреса вже використовується."""


class InMemoryStudentRepository:
    def __init__(self) -> None:
        self._students: dict[UUID, StudentRead] = {}

    def create(self, payload: StudentCreate) -> StudentRead:
        if any(
            student.email.lower() == payload.email.lower()
            for student in self._students.values()
        ):
            raise DuplicateEmailError(payload.email)

        student_id = uuid4()
        student = StudentRead(
            id=student_id,
            **payload.model_dump()
)
self._students[student_id] = student
return student

    def list(self, *, variant_filter: str | None = None) -> list[StudentRead]:
        students = list(self._students.values())
        if variant_filter:
            students = [
                student for student in students
                if variant_filter.lower() in student.group_code.lower()
            ]

        return students

    def get(self, student_id: UUID) -> StudentRead:
        student = self._students.get(student_id)

        if student is None:
            raise StudentNotFoundError(student_id)
        return student

    def update(self, student_id: UUID, payload: StudentUpdate) -> StudentRead:
        student = self.get(student_id)

        update_data = payload.model_dump(exclude_none=True)

        if "email" in update_data:
            new_email = update_data["email"].lower()

            for other_id, other_student in self._students.items():
                if (
                    other_id != student_id
                    and other_student.email.lower() == new_email
                ):
                    raise DuplicateEmailError(new_email)

updated_student = student.model_copy(update=update_data)

self._students[student_id] = updated_student

return updated_student

    def clear(self) -> None:
        self._students.clear()


student_repository = InMemoryStudentRepository()
