from fastapi import APIRouter, BackgroundTasks  # organize all the routes
from schema.request import ChatRequest
from schema.responce import ChatResponse
from services.chat_services import (
    generate_response,
    save_after_response,
)
from services.redis_services import load_history

router = APIRouter(prefix="/chat", tags=["chat"])


# endpoint of the router . endpoint must have the output validator function
@router.post(
    "/message",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
    background_tasks: BackgroundTasks,
):
    response, conversation_id = await generate_response(
        request.user_id,
        request.message,
    )

    background_tasks.add_task(
        save_after_response,
        request.user_id,
        conversation_id,
        response,
    )

    return ChatResponse(response=response)





# endpoint the will bring histry chat from redis.
@router.get("/history/{user_id}")
async def get_history(user_id: str):
    return load_history(user_id=user_id)



