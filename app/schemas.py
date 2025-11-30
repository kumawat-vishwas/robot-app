from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field

class RobotBase(BaseModel):
    id: str = Field(..., description="Unique robot identifier")
    name: str
    type: str
    status: str = Field(..., description="High-level status (e.g. online/offline)")


class RobotCreate(RobotBase):
    battery: int = 100
    location: Optional[str] = None
    mode: str = "idle"
    error_state: Optional[str] = None


class RobotStatusUpdate(BaseModel):
    battery: Optional[int] = Field(
        None, ge=0, le=100, description="Battery percentage from 0 to 100"
    )
    location: Optional[str] = None
    mode: Optional[str] = Field(
        None, description="Mode: idle, charging, active"
    )
    error_state: Optional[str] = None
    status: Optional[str] = Field(
        None, description="High-level status: online, offline, error, etc."
    )


class RobotOut(BaseModel):
    id: str
    name: str
    type: str
    status: str
    battery: int
    location: Optional[str]
    mode: str
    error_state: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True



class RobotLogBase(BaseModel):
    level: str = Field("info", description="info, warn, error")
    message: str


class RobotLogCreate(RobotLogBase):
    pass


class RobotLogOut(RobotLogBase):
    id: int
    robot_id: str
    created_at: datetime

    class Config:
        orm_mode = True
