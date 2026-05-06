"""AI Content Studio — multi-agent content generator."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from app.studio import ContentStudio
from app.schemas import BriefRequest, ContentBundle

logger = logging.getLogger("ai-content-studio")
logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 AI Content Studio booting up")
    app.state.studio = ContentStudio()
    yield
    logger.info("👋 Shutting down")


app = FastAPI(
    title="AI Content Studio",
    description="Multi-agent content generation powered by LLMs",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["meta"])
async def root():
    return {
        "service": "ai-content-studio",
        "version": "0.1.0",
        "docs": "/docs",
    }


@app.get("/health", tags=["meta"])
async def health():
    return {"status": "ok"}


@app.post("/generate", response_model=ContentBundle, tags=["content"])
async def generate(brief: BriefRequest):
    """Generate a multi-channel content bundle from a single brief."""
    try:
        return await app.state.studio.generate(
            brief=brief.brief,
            tone=brief.tone,
            channels=brief.channels,
        )
    except Exception as exc:
        logger.exception("Generation failed")
        raise HTTPException(status_code=500, detail=str(exc))
