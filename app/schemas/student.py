from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field

class StrictModel(BaseModel):
    """Базова модель, яка не приймає невідомих полів."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )
class StudentCreate(StrictModel):
    """Модель створення студента."""

    full_name: str = Field(min_length=1, max_length=120)
    email: EmailStr
    group_code: str = Field(
        pattern=r"^[A-ZА-ЯІЇЄҐ0-9]+-\d{2}$"
    )
class StudentRead(StudentCreate):
    """Модель отримання даних студента."""

    id: UUID
    
class StudentUpdate(StrictModel):
    """Модель часткового оновлення студента."""

full_name: str | None = Field(
    default=None, min_length=1, max_length=120
)
email: EmailStr | None = None
group_code: str | None = Field(
    default=None,
    pattern=r"^[A-ZА-ЯІЇЄҐ0-9]+-\d{2}$"
)
