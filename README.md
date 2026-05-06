<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12,6,30&height=200&section=header&text=AI%20Content%20Studio&fontSize=60&fontAlignY=40&desc=Multi-agent%20content%20generation%20powered%20by%20LLMs&descAlignY=70&fontColor=ffffff&animation=fadeIn" width="100%"/>
</div>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-00F7FF?style=for-the-badge)

</div>

## ✨ O que é

**AI Content Studio** é um orquestrador de agentes LLM que transforma um briefing em um pacote de conteúdo completo: copy de landing page, post de Instagram, roteiro de Reels e e-mail de nutrição — tudo coerente, com tom de voz consistente, e em < 30 segundos.

## 🎯 Por que isso importa

Criadores de conteúdo gastam horas adaptando a mesma mensagem para cada canal. Esta ferramenta resolve isso com um pipeline multi-agente onde cada agente é especialista em um formato.

## 🏗️ Arquitetura

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   Briefing  │ ──► │  Orchestrator│ ──► │   Agents    │
│   (input)   │     │  (FastAPI)   │     │  (parallel) │
└─────────────┘     └──────────────┘     └─────────────┘
                                                │
                          ┌─────────────────────┼─────────────────────┐
                          ▼                     ▼                     ▼
                    ┌──────────┐         ┌──────────┐         ┌──────────┐
                    │  Landing │         │ Instagram│         │  Reels   │
                    │   Copy   │         │   Post   │         │  Script  │
                    └──────────┘         └──────────┘         └──────────┘
```

## 🚀 Quick start

```bash
git clone https://github.com/gaab-dev/ai-content-studio
cd ai-content-studio
pip install -r requirements.txt
cp .env.example .env  # adicione sua OPENAI_API_KEY
uvicorn app.main:app --reload
```

Acesse `http://localhost:8000/docs` pra ver a UI interativa.

## 📦 Stack

- **FastAPI** — API assíncrona com OpenAPI auto-gerado
- **OpenAI / Anthropic** — modelos LLM (configurável via env)
- **Pydantic v2** — validação de schema
- **asyncio** — execução paralela de agentes
- **httpx** — chamadas HTTP async

## 🧪 Exemplo de uso

```python
from app.studio import ContentStudio

studio = ContentStudio()
result = await studio.generate(
    brief="Hambúrguer artesanal delivery em Quixeramobim, ticket médio R$25",
    tone="acolhedor mas direto",
    channels=["landing", "instagram", "reels", "email"]
)

print(result.landing.headline)
# → "O hambúrguer que você lembra. Aqui em Quixeramobim."
```

## 🗺️ Roadmap

- [x] Pipeline multi-agente paralelo
- [x] FastAPI + Swagger
- [ ] Front-end Next.js com streaming
- [ ] Suporte a Claude (Anthropic)
- [ ] Cache Redis pra prompts repetidos

## 📄 Licença

MIT © Felipe Gabriel ([@gaab-dev](https://github.com/gaab-dev))
