# app/models.py
from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    Integer,
    DateTime,
    Text,
    ForeignKey,
)
from sqlalchemy.orm import relationship

from .database import Base


class Robot(Base):
    __tablename__ = "robots"

    id = Column(String, primary_key=True, index=True)  
    name = Column(String, nullable=False, index=True)
    type = Column(String, nullable=False)
    status = Column(String, nullable=False, default="inactive")  
    battery = Column(Integer, nullable=False, default=100)  
    location = Column(String, nullable=True)
    mode = Column(String, nullable=False, default="idle")
    error_state = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

    logs = relationship("RobotLog", back_populates="robot", cascade="all, delete-orphan")


class RobotLog(Base):
    __tablename__ = "robot_logs"

    id = Column(Integer, primary_key=True, index=True)
    robot_id = Column(String, ForeignKey("robots.id"), nullable=False, index=True)
    level = Column(String, nullable=False, default="info") 
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    robot = relationship("Robot", back_populates="logs")
