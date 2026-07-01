import json
import threading
from datetime import datetime
from sqlalchemy.orm import Session
from ..models import Workflow, WorkflowRun
from ..schemas import WorkflowCreate, WorkflowUpdate, WorkflowRunCreate
from fastapi import HTTPException


def create_workflow_service(workflow: WorkflowCreate, user_id: int, db: Session) -> Workflow:
    db_workflow = Workflow(
        user_id=user_id,
        name=workflow.name,
        description=workflow.description,
        definition=json.dumps(workflow.definition)
    )
    db.add(db_workflow)
    db.commit()
    db.refresh(db_workflow)
    return db_workflow


def list_workflows_service(user_id: int, db: Session) -> list:
    return db.query(Workflow).filter(Workflow.user_id == user_id).all()


def get_workflow_service(workflow_id: int, user_id: int, db: Session) -> Workflow:
    workflow = db.query(Workflow).filter(Workflow.id == workflow_id, Workflow.user_id == user_id).first()
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflow


def update_workflow_service(workflow_id: int, workflow: WorkflowUpdate, user_id: int, db: Session) -> Workflow:
    db_workflow = db.query(Workflow).filter(Workflow.id == workflow_id, Workflow.user_id == user_id).first()
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")

    if workflow.name is not None:
        db_workflow.name = workflow.name
    if workflow.description is not None:
        db_workflow.description = workflow.description
    if workflow.definition is not None:
        db_workflow.definition = json.dumps(workflow.definition)
    if workflow.status is not None:
        db_workflow.status = workflow.status

    db.commit()
    db.refresh(db_workflow)
    return db_workflow


def run_workflow_service(workflow_id: int, run_request: WorkflowRunCreate, user_id: int, db: Session) -> WorkflowRun:
    workflow = db.query(Workflow).filter(Workflow.id == workflow_id, Workflow.user_id == user_id).first()
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")

    workflow_run = WorkflowRun(
        workflow_id=workflow_id,
        status="running",
        input_data=json.dumps(run_request.input_data) if run_request.input_data else None
    )
    db.add(workflow_run)
    db.commit()
    db.refresh(workflow_run)

    def execute():
        try:
            workflow_def = json.loads(workflow.definition)
            result = {"result": f"Workflow '{workflow_def.get('name', 'unknown')}' executed", "input": run_request.input_data}
            workflow_run.status = "completed"
            workflow_run.output_data = json.dumps(result)
            workflow_run.completed_at = datetime.now()
        except Exception as e:
            workflow_run.status = "failed"
            workflow_run.error = str(e)
        db.commit()

    thread = threading.Thread(target=execute)
    thread.daemon = True
    thread.start()

    return workflow_run


def list_workflow_runs_service(workflow_id: int, user_id: int, db: Session) -> list:
    workflow = db.query(Workflow).filter(Workflow.id == workflow_id, Workflow.user_id == user_id).first()
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return db.query(WorkflowRun).filter(WorkflowRun.workflow_id == workflow_id).all()