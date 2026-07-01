import os
from fastapi import FastAPI, Depends, HTTPException, Header, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional

from .database import engine, get_db, Base
from .models import User
from .schemas import (
    UserCreate, UserLogin, UserResponse, Token,
    ChatMessageCreate, ChatMessageResponse,
    ChatRequest, ChatResponse,
    DocumentUploadResponse, DocumentListResponse, DocumentQuestion, DocumentAnswer,
    WorkflowCreate, WorkflowUpdate, WorkflowResponse, WorkflowRunCreate, WorkflowRunResponse,
    TaskCreate, TaskUpdate, TaskResponse,
    NotificationResponse,
    AISuggestionResponse
)
from .auth import create_user, authenticate_user, create_access_token, get_password_hash
from datetime import timedelta

Base.metadata.create_all(bind=engine)

app = FastAPI(title="cogniops AI Assistant / Automation Portal", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Auth endpoints
@app.post("/auth/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = create_user(user, db)
    return db_user

@app.post("/auth/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    authenticated_user = authenticate_user(user, db)
    if not authenticated_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token = create_access_token(data={"sub": str(authenticated_user.id)})
    return {"access_token": access_token, "token_type": "bearer"}


# Chat Interface
@app.post("/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.chat import handle_chat_request
    return handle_chat_request(request, x_user_id, db)


@app.get("/chat/history", response_model=List[ChatMessageResponse])
def get_chat_history(
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.chat import get_user_chat_history
    return get_user_chat_history(x_user_id, db)


# Document Q&A
@app.post("/documents/upload")
async def upload_document(
    file,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.document import upload_document_service
    return await upload_document_service(file, x_user_id, db)


@app.get("/documents", response_model=List[DocumentListResponse])
def list_documents(
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.document import list_documents_service
    return list_documents_service(x_user_id, db)


@app.post("/documents/answer")
def answer_question(
    question: DocumentQuestion,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.document import answer_question_service
    return answer_question_service(question, x_user_id, db)


# Workflow Automation
@app.post("/workflows", response_model=WorkflowResponse)
def create_workflow(
    workflow: WorkflowCreate,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.workflow import create_workflow_service
    return create_workflow_service(workflow, x_user_id, db)


@app.get("/workflows", response_model=List[WorkflowResponse])
def list_workflows(
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.workflow import list_workflows_service
    return list_workflows_service(x_user_id, db)


@app.get("/workflows/{workflow_id}", response_model=WorkflowResponse)
def get_workflow(
    workflow_id: int,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.workflow import get_workflow_service
    return get_workflow_service(workflow_id, x_user_id, db)


@app.put("/workflows/{workflow_id}", response_model=WorkflowResponse)
def update_workflow(
    workflow_id: int,
    workflow: WorkflowUpdate,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.workflow import update_workflow_service
    return update_workflow_service(workflow_id, workflow, x_user_id, db)


@app.post("/workflows/{workflow_id}/runs", response_model=WorkflowRunResponse)
def run_workflow(
    workflow_id: int,
    run_request: WorkflowRunCreate,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.workflow import run_workflow_service
    return run_workflow_service(workflow_id, run_request, x_user_id, db)


@app.get("/workflows/{workflow_id}/runs", response_model=List[WorkflowRunResponse])
def list_workflow_runs(
    workflow_id: int,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.workflow import list_workflow_runs_service
    return list_workflow_runs_service(workflow_id, x_user_id, db)


# Tasks
@app.post("/tasks", response_model=TaskResponse)
def create_task(
    task: TaskCreate,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.task import create_task_service
    return create_task_service(task, x_user_id, db)


@app.get("/tasks", response_model=List[TaskResponse])
def list_tasks(
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.task import list_tasks_service
    return list_tasks_service(x_user_id, db)


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task: TaskUpdate,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.task import update_task_service
    return update_task_service(task_id, task, x_user_id, db)


@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.task import delete_task_service
    return delete_task_service(task_id, x_user_id, db)


# Notifications
@app.get("/notifications", response_model=List[NotificationResponse])
def list_notifications(
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.notification import list_notifications_service
    return list_notifications_service(x_user_id, db)


@app.get("/notifications/unread", response_model=List[NotificationResponse])
def list_unread_notifications(
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.notification import list_unread_notifications_service
    return list_unread_notifications_service(x_user_id, db)


@app.put("/notifications/{notification_id}/read")
def mark_notification_read(
    notification_id: int,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.notification import mark_notification_read_service
    return mark_notification_read_service(notification_id, x_user_id, db)


# AI Suggestions
@app.get("/suggestions", response_model=List[AISuggestionResponse])
def list_suggestions(
    type: Optional[str] = None,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.suggestion import list_suggestions_service
    return list_suggestions_service(x_user_id, db, type)


@app.put("/suggestions/{suggestion_id}/dismiss")
def dismiss_suggestion(
    suggestion_id: int,
    x_user_id: int = Header(..., alias="X-User-ID"),
    db: Session = Depends(get_db)
):
    from .services.suggestion import dismiss_suggestion_service
    return dismiss_suggestion_service(suggestion_id, x_user_id, db)


@app.get("/", response_model=dict)
def root():
    return {"message": "cogniops AI Assistant / Automation Portal", "docs": "/docs"}