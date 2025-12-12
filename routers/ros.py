from fastapi import APIRouter, HTTPException
from ..schemas import GoalResponse, GoToResponse, StateResponse, CancelResponse
from ..config import AVAILABLE_LOCATIONS
from ..services import ros_service

router = APIRouter(prefix="/ros", tags=["ROS"])

ROS_STATES = {
    0: "PENDING",
    1: "ACTIVE",
    2: "PREEMPTED",
    3: "SUCCEEDED",
    4: "ABORTED",
    5: "REJECTED",
    6: "PREEMPTING",
    7: "RECALLING",
    8: "RECALLED",
    9: "LOST",
}

ROS_COMM_STATE = {
    0: "WAITING_FOR_GOAL_ACK",
    1: "PENDING",
    2: "ACTIVE",
    3: "WAITING_FOR_RESULT",
    4: "WAITING_FOR_CANCEL_ACK",
    5: "RECALLING",
    6: "PREEMPTING",
    7: "DONE",
    8: "LOST"
}

@router.get("/goal", response_model=GoalResponse)
async def get_available_goals():
    locals_list = list(AVAILABLE_LOCATIONS.keys())
    return GoalResponse(available_locals=locals_list)

@router.get("/goTo/{location}", response_model=GoToResponse)
async def go_to_location(location: str):
    try:
        if location in AVAILABLE_LOCATIONS:
            target_location = AVAILABLE_LOCATIONS[location]
        else:
            target_location = AVAILABLE_LOCATIONS["Home"]
        
        result = ros_service.send_goal(target_location)
        
        if result is not None and result != 9:
            return GoToResponse(result=ROS_STATES[result])
        else:
            raise HTTPException(status_code=400, detail=str(result))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/status", response_model=StateResponse)
async def get_status():
    result = ros_service.get_state()
    
    if result:
        return StateResponse(
            goal_state=ROS_STATES[result[0]],
            comm_state=ROS_COMM_STATE[result[1]]
        )
    else:
        raise HTTPException(status_code=400, detail="Goal não encontrada.")

@router.delete("/cancel", response_model=CancelResponse)
async def cancel_goals():
    try:
        ros_service.cancel_all_goals()
        return CancelResponse(result="Mensagem de cancelamento enviada.")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
