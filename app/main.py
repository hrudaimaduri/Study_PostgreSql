from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI,HTTPException,status
from sqlmodel import Session, select
from app.database import create_db_and_tables,get_session
from app.models import Notebook,NotebookCreate,NotebookUpdate

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(title="Study Notes API",lifespan=lifespan)

@app.post("/notebooks",response_model=Notebook,status_code=status.HTTP_201_CREATED)
def create_notebook(
    payload: NotebookCreate, session:Session= Depends(get_session)) -> Notebook:
    notebook = Notebook.model_validate(payload)
    session.add(notebook)
    session.commit()
    session.refresh(notebook)
    return notebook


@app.get("/notebooks",response_model=list[Notebook])
def list_notebooks(
    subject: str | None = None,
    is_studied: bool | None = None,
    session: Session = Depends(get_session)) -> list[Notebook]:
    query = select(Notebook)
    if subject:
        query = query.where(Notebook.subject.ilike(subject))

    if is_studied is not None:
        query = query.where(Notebook.is_studied == is_studied)

    return list(session.exec(query).all())

@app.get("/notebooks/{notebook_id}", response_model=Notebook)
def get_notebook(
    notebook_id:int , session: Session = Depends(get_session)) -> Notebook:
    notebook = session.get(Notebook,notebook_id)
    if not notebook:
        raise HTTPException(status_code=404,detail="Notebook not found.")
    return notebook

@app.patch("/notebooks/{notebook_id}", response_model=Notebook)
def update_notebook(
    notebook_id: int,
    payload: NotebookUpdate,
    session: Session = Depends(get_session)) -> Notebook:
    notebook = session.get(Notebook, notebook_id)
    if not notebook:
        raise HTTPException(status_code=404, detail="Notebook not found.")

    update_data = payload.model_dump(exclude_unset=True)
    notebook.sqlmodel_update(update_data)
    session.add(notebook)
    session.commit()
    session.refresh(notebook)
    return notebook

@app.delete("/notebooks/{notebook_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_notebook(
    notebook_id: int, session: Session = Depends(get_session)
) -> None:
    notebook = session.get(Notebook, notebook_id)
    if not notebook:
        raise HTTPException(status_code=404, detail="Notebook not found.")
    session.delete(notebook)
    session.commit()

