# from fastapi import FastAPI
# from routers.chat import router as chat_router

# app = FastAPI(title='chatbot api')

# # this help to add more routes in one api.
# app.include_router(chat_router)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.chat import router as chat_router

app = FastAPI(title="chatbot api")


# ----------------------------------------
# CORS
# ----------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ----------------------------------------
# Routers
# ----------------------------------------

app.include_router(chat_router)
