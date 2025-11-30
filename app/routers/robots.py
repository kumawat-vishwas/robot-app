from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.auth import get_api_key
from app.database import get_db

router = APIRouter(
    prefix="/robots",
    tags=["robots"],
    dependencies=[Depends(get_api_key)],
)


@router.post(
    "",
    response_model=schemas.RobotOut,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new robot",
)
def create_robot(
    robot: schemas.RobotCreate,
    db: Session = Depends(get_db),
):
    existing = db.query(models.Robot).filter(models.Robot.id == robot.id).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": f"Robot with id '{robot.id}' already exists"},
        )

    db_robot = models.Robot(
        id=robot.id,
        name=robot.name,
        type=robot.type,
        status=robot.status,
        battery=robot.battery,
        location=robot.location,
        mode=robot.mode,
        error_state=robot.error_state,
    )
    db.add(db_robot)
    db.commit()
    db.refresh(db_robot)
    return db_robot


@router.patch(
    "/{robot_id}/status",
    response_model=schemas.RobotOut,
    summary="Update robot status fields",
)
def update_robot_status(
    robot_id: str,
    status_update: schemas.RobotStatusUpdate,
    db: Session = Depends(get_db),
):
    db_robot = db.query(models.Robot).filter(models.Robot.id == robot_id).first()
    if not db_robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": f"Robot with id '{robot_id}' not found"},
        )

    update_data = status_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_robot, key, value)

    db.commit()
    db.refresh(db_robot)
    return db_robot


@router.get(
    "",
    response_model=List[schemas.RobotOut],
    summary="Get all robots",
)
def list_robots(db: Session = Depends(get_db)):
    robots = db.query(models.Robot).all()
    return robots


@router.get(
    "/{robot_id}",
    response_model=schemas.RobotOut,
    summary="Get a specific robot by ID",
)
def get_robot(
    robot_id: str,
    db: Session = Depends(get_db),
):
    db_robot = db.query(models.Robot).filter(models.Robot.id == robot_id).first()
    if not db_robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": f"Robot with id '{robot_id}' not found"},
        )
    return db_robot
