"""Content Studio orchestrator — runs agents in parallel."""
import asyncio
import os
import time
from typing import List

from openai import AsyncOpenAI

from app.schemas import (
    ContentBundle,
    LandingCopy,
    InstagramPost,
    ReelsScript,
    EmailNurture,
)


SYSTEM_PROMPTS = {
    "landing": """Você é copywriter sênior de landing pages.
Devolva JSON com chaves: headline, subheadline, cta, bullets (lista de 3 strings).
Seja claro, direto, focado em benefício. Sem buzzword.""",
    "instagram": """Você é social media especialista.
Devolva JSON com chaves: caption (até 2200 chars), hashtags (lista de 8-12 strings sem #).
Use linguagem natural, hook forte na 1ª linha.""",
    "reels": """Você é roteirista de Reels virais.
Devolva JSON com chaves: hook (1 frase), body (3-5 frases), cta (1 frase), duration_seconds (15, 30, 60 ou 90).
Hook precisa parar o scroll em 1 segundo.""",
    "email": """Você é especialista em e-mail marketing.
Devolva JSON com chaves: subject, preview, body_markdown.
Subject < 50 chars. Body em markdown, escaneável.""",
}


class ContentStudio:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = os.getenv("MODEL", "gpt-4o-mini")

    async def _agent(self, channel: str, brief: str, tone: str) -> dict:
        """Run a single agent for a given channel."""
        system = SYSTEM_PROMPTS[channel]
        user = f"BRIEFING:\n{brief}\n\nTOM DE VOZ: {tone}\n\nResponda APENAS com JSON válido."
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            response_format={"type": "json_object"},
            temperature=0.8,
        )
        import json
        return json.loads(response.choices[0].message.content)

    async def generate(
        self, brief: str, tone: str, channels: List[str]
    ) -> ContentBundle:
        started = time.perf_counter()
        tasks = [self._agent(ch, brief, tone) for ch in channels]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        bundle = ContentBundle()
        mapping = {
            "landing": ("landing", LandingCopy),
            "instagram": ("instagram", InstagramPost),
            "reels": ("reels", ReelsScript),
            "email": ("email", EmailNurture),
        }
        for ch, result in zip(channels, results):
            if isinstance(result, Exception):
                continue
            attr, model = mapping[ch]
            setattr(bundle, attr, model(**result))

        bundle.metadata = {
            "elapsed_seconds": round(time.perf_counter() - started, 2),
            "model": self.model,
            "channels_requested": channels,
        }
        return bundle
