from pydantic import BaseModel
from typing import List, Optional

class GoalResponse(BaseModel):
    available_locals: List[str]

class GoToResponse(BaseModel):
    result: str

class StateResponse(BaseModel):
    goal_state: str
    comm_state: str

class CancelResponse(BaseModel):
    result: str

class VersionResponse(BaseModel):
    version: str

class ExpressionRequest(BaseModel):
    expressionValues: List[int]

class ExpressionResponse(BaseModel):
    result: str
    sentExpressions: List[int]

class ExpressionByNumberResponse(BaseModel):
    result: str
    expressionNumber: int
    expressionBits: str

class ExpressionByBitsResponse(BaseModel):
    result: str
    expressionNumber: int
    expressionBits: str

class ErrorResponse(BaseModel):
    error: str
    message: Optional[str] = None
