from sqlmodel import Field, SQLModel

class NotebookBase(SQLModel):
    title: str = Field(min_length=2,max_length=100)
    category: str = Field(max_length=50)
    subject: str = Field(index=True,max_length=50)
    is_owned: bool = True
    is_studied: bool = False

class Notebook(NotebookBase, table=True):
    id: int|None = Field(default=None,primary_key=True)

class NotebookCreate(NotebookBase):
    pass

class NotebookUpdate(SQLModel):
    title: str | None = None
    category: str | None = None
    subject: str | None = None
    is_owned: bool | None = None
    is_studied: bool | None = None