from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ExampleBase(BaseModel):
    user: str
    assistant: str

class ExampleCreate(ExampleBase):
    pass

class Example(ExampleBase):
    id: int
    context_id: int

    class Config:
        orm_mode = True

class ContextBase(BaseModel):
    name: str
    system_prompt: str

class ContextCreate(ContextBase):
    examples: Optional[List[ExampleCreate]] = []

class Context(ContextBase):
    id: int
    examples: List[Example] = []

    class Config:
        orm_mode = True

class InteractionBase(BaseModel):
    user_message: str
    ai_response: str
    validated: bool = True

class InteractionCreate(InteractionBase):
    context_id: int

class Interaction(InteractionBase):
    id: int
    created_at: datetime
    context_id: int

    class Config:
        orm_mode = True

class ChatRequest(BaseModel):
    context: str
    message: str

class ChatResponse(BaseModel):
    response: str