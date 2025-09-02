from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Boolean, func
from sqlalchemy.orm import relationship
from app.database import Base

class Context(Base):
    __tablename__ = "contexts"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, index=True)
    system_prompt = Column(Text)
    examples = relationship("Example", back_populates="context")
    interactions = relationship("Interaction", back_populates="context")

class Example(Base):
    __tablename__ = "examples"
    
    id = Column(Integer, primary_key=True, index=True)
    user = Column(Text)
    assistant = Column(Text)
    context_id = Column(Integer, ForeignKey("contexts.id"))
    context = relationship("Context", back_populates="examples")

class Interaction(Base):
    __tablename__ = "interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_message = Column(Text)
    ai_response = Column(Text)
    validated = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    context_id = Column(Integer, ForeignKey("contexts.id"))
    context = relationship("Context", back_populates="interactions")