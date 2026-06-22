# mAi Town — AI Phone Characters Installation

> An interactive AI installation built around a physical telephone. Visitors call AI-powered
> characters, each with a unique personality, voice, individual memories, and shared social awareness.

---

## Project Vision

The phone is not a utility. The phone is a portal into a living social world.

Characters remember visitors, discuss previous conversations, form opinions, gossip, reference event
happenings, and react to time and activity. Visitors should feel *"I am talking to someone who exists
here"* rather than *"I am using an AI."*

---

## Documentation

| Document | Description |
|---|---|
| [`docs/design.md`](docs/design.md) | System Design & Development Document (v1.0) |
| [`docs/technical.md`](docs/technical.md) | Technical Architecture & Service Specifications |
| [`docs/TICKETS.md`](docs/TICKETS.md) | Active development tickets & issue tracking |
| [`docs/DATA_MODEL.md`](docs/DATA_MODEL.md) | Database schema & data structures |
| [`docs/API.md`](docs/API.md) | Internal service API reference |

---

## Architecture Overview

```
┌──────────────────┐
│   Phone System   │
│  (SIP / Pi)      │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────┐
│  Conversation Orchestrator│
└──────┬──────┬──────┬─────┘
       │      │      │
       ▼      ▼      ▼
   STT API  LLM API  TTS API
       │
       ▼
   Memory API → Retrieval API → Gossip API
```

All services communicate over HTTP with JSON. See [`docs/API.md`](docs/API.md).

---

## Services

| Service | Port | Responsibility |
|---|---|---|
| `stt` | 8001 | Whisper transcription + VAD |
| `llm` | 8002 | Ollama prompt / response |
| `tts` | 8003 | OmniVoice audio generation |
| `memory` | 8004 | Conversation storage + retrieval |
| `retrieval` | 8005 | Embeddings + vector search |
| `gossip` | 8006 | Fact → rumor transformation |
| `characters` | 8007 | Character data and profiles |
| `gpu_manager` | 8008 | Cloud GPU lifecycle |
| `event` | 8009 | Event schedule + context |
| `orchestrator` | 8000 | Call flow coordination |

---

## Folder Structure

```
mAi_town/
├── services/
│   ├── stt/
│   ├── tts/
│   ├── llm/
│   ├── memory/
│   ├── retrieval/
│   ├── gossip/
│   ├── characters/
│   ├── gpu_manager/
│   └── event/
├── orchestrator/
├── tools/          # Dev/debug utilities
├── configs/        # Character JSON, env templates
├── tests/          # Per-service test suites
└── docs/           # All project documentation
```

---

## Development Roadmap

| Phase | Scope |
|---|---|
| Phase 1 | Single phone, single character, basic memory |
| Phase 2 | Multiple characters, shared memory |
| Phase 3 | Gossip system, event retrieval (RAG) |
| Phase 4 | Outbound calls, character agency |
| Phase 5 | Multi-event persistent universe |

See [`docs/TICKETS.md`](docs/TICKETS.md) for active tasks tied to GitHub Issues.

---

## Compute Architecture

- **Raspberry Pi** — Always-on: SIP, audio routing, character selection, GPU orchestration
- **Cloud GPU (RTX 4090 class)** — On-demand: Ollama LLM, Whisper STT, OmniVoice TTS

Expected cost per event: €10–€50 (1–3 GPU hours/day @ 30 calls/day).

---

## License

Private — internal project use only.
