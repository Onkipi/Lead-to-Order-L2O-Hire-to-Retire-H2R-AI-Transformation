from fastapi import FastAPI
from api.routes_l2o import router as l2o_router
from api.routes_h2r import router as h2r_router

app = FastAPI()

app.include_router(l2o_router, prefix="/l2o")
app.include_router(h2r_router, prefix="/h2r")
