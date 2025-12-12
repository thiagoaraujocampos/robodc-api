from fastapi import APIRouter, HTTPException
from ..schemas import ExpressionRequest, ExpressionResponse, ExpressionByNumberResponse, ExpressionByBitsResponse
from ..config import settings, LED_EXPRESSIONS
import bluetooth as bt

router = APIRouter(prefix="/led", tags=["LED"])

@router.post("/changeExpression", response_model=ExpressionResponse)
async def change_expression(request: ExpressionRequest):
    try:
        expression_values = request.expressionValues
        
        if not expression_values:
            raise HTTPException(status_code=400, detail="A lista de expressionValues está vazia.")
        
        socket = bt.BluetoothSocket(bt.RFCOMM)
        socket.connect((settings.BLUETOOTH_ADDRESS, settings.BLUETOOTH_PORT))
        
        for expression_value in expression_values:
            socket.send(bytes([int(expression_value)]))
        
        socket.close()
        
        return ExpressionResponse(
            result="OK",
            sentExpressions=expression_values
        )
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Request to change robot expression failed: {str(e)}"
        )

@router.get("/changeExpression/{expressionNumber}", response_model=ExpressionByNumberResponse)
async def change_expression_by_number(expressionNumber: int):
    try:
        socket = bt.BluetoothSocket(bt.RFCOMM)
        socket.connect((settings.BLUETOOTH_ADDRESS, settings.BLUETOOTH_PORT))
        socket.send(bytes([int(expressionNumber)]))
        socket.close()
        
        return ExpressionByNumberResponse(
            result="OK",
            expressionNumber=expressionNumber,
            expressionBits=bin(int(expressionNumber))
        )
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Request to change robot expression failed: {str(e)}"
        )

@router.get("/changeExpressionByBits/{expressionBits}", response_model=ExpressionByBitsResponse)
async def change_expression_by_bits(expressionBits: str):
    try:
        socket = bt.BluetoothSocket(bt.RFCOMM)
        socket.connect((settings.BLUETOOTH_ADDRESS, settings.BLUETOOTH_PORT))
        socket.send(bytes([int(expressionBits, 2)]))
        socket.close()
        
        return ExpressionByBitsResponse(
            result="OK",
            expressionNumber=int(expressionBits, 2),
            expressionBits=expressionBits
        )
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Request to change robot expression failed: {str(e)}"
        )

@router.get("/getExpressionsList")
async def get_expressions_list():
    try:
        return LED_EXPRESSIONS
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Request to get expressions list failed: {str(e)}"
        )
