import os
from typing import List

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Issue
from schemas import IssueCreate, IssueResponse, IssueUpdate
from similarity import find_similar_issues

load_dotenv()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DevInsight AI Lite - Issue Management API",
    debug=os.getenv("APP_ENV", "development") == "development",
)
templates = Jinja2Templates(directory="templates")


class IssueCheckRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    description: str = Field(..., min_length=5, max_length=2000)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/issues", response_model=IssueResponse, status_code=status.HTTP_201_CREATED)
def create_issue(payload: IssueCreate, db: Session = Depends(get_db)):
    try:
        issue = Issue(**payload.model_dump())
        db.add(issue)
        db.commit()
        db.refresh(issue)
        return issue
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create issue in database.",
        )


@app.get("/issues", response_model=List[IssueResponse])
def list_issues(db: Session = Depends(get_db)):
    return db.query(Issue).all()


@app.get("/issues/{issue_id}", response_model=IssueResponse)
def get_issue(issue_id: int, db: Session = Depends(get_db)):
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found."
        )
    return issue


@app.put("/issues/{issue_id}", response_model=IssueResponse)
def update_issue(
    issue_id: int, payload: IssueUpdate, db: Session = Depends(get_db)
):
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found."
        )

    updates = payload.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(issue, key, value)

    try:
        db.commit()
        db.refresh(issue)
        return issue
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update issue.",
        )


@app.delete("/issues/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: int, db: Session = Depends(get_db)):
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found."
        )

    try:
        db.delete(issue)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete issue.",
        )


@app.post("/api/issues/check-duplicate")
def check_duplicate(payload: IssueCheckRequest, db: Session = Depends(get_db)):
    issues = db.query(Issue).all()
    existing = [
        {
            "id": i.id,
            "title": i.title or "",
            "description": getattr(i, "description", "") or "",
        }
        for i in issues
    ]
    matches = find_similar_issues(
        f"{payload.title} {payload.description}", existing
    )
    return {"matches": matches, "is_potential_duplicate": len(matches) > 0}