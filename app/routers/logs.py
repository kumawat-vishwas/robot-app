from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.auth import get_api_key
from app.database import get_db

router = APIRouter(
    prefix="/robots",
    tags=["logs"],
    dependencies=[Depends(get_api_key)],
)


@router.post(
    "/{robot_id}/logs",
    response_model=schemas.RobotLogOut,
    status_code=status.HTTP_201_CREATED,
    summary="Create a log entry for a robot",
)
def create_robot_log(
    robot_id: str,
    log: schemas.RobotLogCreate,
    db: Session = Depends(get_db),
):
    robot = db.query(models.Robot).filter(models.Robot.id == robot_id).first()
    if not robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": f"Robot with id '{robot_id}' not found"},
        )

    db_log = models.RobotLog(
        robot_id=robot_id,
        level=log.level,
        message=log.message,
    )
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log


@router.get(
    "/{robot_id}/logs",
    response_model=List[schemas.RobotLogOut],
    summary="Get logs for a robot (optionally filter by level)",
)
def get_robot_logs(
    robot_id: str,
    level: Optional[str] = Query(
        None, description="Filter by log level, e.g. info/warn/error"
        ),
    db: Session = Depends(get_db),
):
    robot = db.query(models.Robot).filter(models.Robot.id == robot_id).first()
    if not robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": f"Robot with id '{robot_id}' not found"},
        )

    query = db.query(models.RobotLog).filter(models.RobotLog.robot_id == robot_id)
    if level:
        query = query.filter(models.RobotLog.level == level)

    logs = query.order_by(models.RobotLog.created_at.desc()).all()
    return logs