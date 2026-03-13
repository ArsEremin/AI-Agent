from pathlib import Path

from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from core.config import load_config
from domain.client_context import ClientContext
from llm.llm_factory import LLMFactory
from repositories.client_config_repository import ClientConfigRepository
from repositories.history_repository import HistoryRepository
from services.chat_orchestrator import ChatOrchestrator
from api.schemas import ChatRequest, ChatResponse, ResetRequest
from services.transport_gateway import TransportGateway

BASE_DIR = Path(__file__).resolve().parent.parent
WEB_DIR = BASE_DIR / "transports" / "web"
STATIC_DIR = WEB_DIR / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app_config = load_config()
    history_repo = HistoryRepository(max_messages=12)
    client_config_repo = ClientConfigRepository()
    llm_factory = LLMFactory(app_config)

    orchestrator = ChatOrchestrator(
        client_config_repo=client_config_repo,
        llm_factory=llm_factory,
        history_repo=history_repo
    )

    gateway = TransportGateway(orchestrator)

    app.state.orchestrator = orchestrator
    app.state.history_repo = history_repo
    app.state.client_config_repo = client_config_repo
    app.state.gateway = gateway

    yield


app = FastAPI(title="AI Agent", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:8000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/healthz")
def healthz_check():
    return {"status": "ok"}


@app.post("/v1/chat")
def chat(request: ChatRequest) -> ChatResponse:
    client_id = request.client_id
    user_id = request.user_id
    session_id = request.session_id
    channel = request.channel
    text = request.text

    context = ClientContext(client_id, user_id, session_id)
    answer = app.state.orchestrator.reply(context, text)

    return ChatResponse(answer=answer)


@app.get("/")
def index() -> FileResponse:
    index_file = WEB_DIR / "index.html"
    return FileResponse(index_file)


@app.post("/v1/reset")
def reset_session(request: ResetRequest):
    context = ClientContext(
        client_id=request.client_id,
        user_id=request.user_id,
        session_id=request.session_id
    )

    app.state.history_repo.remove_messages(context)
    return {"status": "ok"}


@app.get("/v1/client-model/{client_id}")
def get_client_model(client_id: str):
    client_config = app.state.client_config_repo.get_config_by_id(client_id)
    return {"client_id": client_id, "model_name": client_config.model}