from pydantic import BaseModel, ConfigDict


class StrictModel(BaseModel):
    """Базова модель, яка не приймає невідомих полів."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class StudentCreate(StrictModel):
    # TODO: додайте full_name, email і group_code з обмеженнями.
    full_name: str
    email: str
    group_code: str


class StudentRead(StudentCreate):
    # TODO: додайте серверний ідентифікатор id.
    id: int


class StudentUpdate(StrictModel):
    # TODO: оголосіть дозволені необов’язкові поля для часткового оновлення.
    full_name: str | None = None
    email: str | None = None
    grout_code: str | None = None
