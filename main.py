from fastapi import FastAPI

from routers.pms import router as pms_router

app = FastAPI()
app.include_router(pms_router)