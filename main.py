from typing import Union
import logging

from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse, HTMLResponse


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def read_root():
    return "<h1>hello ana banana</h1>"


@app.get("/items/{item_id}")
async def read_item(item_id: int, query: Union[str, None] = None):
    return {"item_id": item_id, "query": query}

@app.get("/query-params")
async def read_params(request: Request):
    all_params = request.query_params
    params_dict = dict(all_params)
    logger.info("params", all_params)
    return {"params": params_dict}

@app.post("/payload")
async def read_payload(request: Request):
    payload = await request.json()
    payload_dict = dict(payload)
    return payload_dict