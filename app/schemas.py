"""Pydantic schemas for the API."""
from pydantic import BaseModel, Field
from typing import List, Optional


class BriefRequest(BaseModel):
    brief: str = Field(..., min_length=10, description="The product / offer briefing")
    tone: str = Field(default="profissional", description="Tone of voice")
    channels: List[str] = Field(
        default=["landing", "instagram", "reels", "email"],
        description="Output channels to generate",
    )


class LandingCopy(BaseModel):
    headline: str
    subheadline: str
    cta: str
    bullets: List[str]


class InstagramPost(BaseModel):
    caption: str
    hashtags: List[str]


class ReelsScript(BaseModel):
    hook: str
    body: str
    cta: str
    duration_seconds: int


class EmailNurture(BaseModel):
    subject: str
    preview: str
    body_markdown: str


class ContentBundle(BaseModel):
    landing: Optional[LandingCopy] = None
    instagram: Optional[InstagramPost] = None
    reels: Optional[ReelsScript] = None
    email: Optional[EmailNurture] = None
    metadata: dict = Field(default_factory=dict)
