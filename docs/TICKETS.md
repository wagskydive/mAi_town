# mAi Town — Development Tickets

> **Living document.** Updated by each developer as work progresses.
> Every ticket maps 1-to-1 with a GitHub Issue in `.github/ISSUES.json`.
> When you start a ticket, add your name and date. When complete, check all boxes and close the GitHub Issue.

**Design reference:** `docs/design.md` (System Design & Development Document v1.0)
**Technical reference:** `docs/technical.md` (Service Architecture & API Specifications)

---

## How to Use This Document

1. Claim a ticket by adding `[Dev: yourname | Started: YYYY-MM-DD]` below the issue heading.
2. Work through the checkboxes. Add sub-tasks if you discover them.
3. Add a **Notes** section with decisions made, blockers, or deviations from spec.
4. When done: check all boxes, add `[Completed: YYYY-MM-DD]`, and close the GitHub Issue.
5. If a ticket spawns new work, create a new ticket at the bottom of this document and open a new GitHub Issue.

---

## Milestones

| Milestone | Issues | Status |
|---|---|---|
| **Phase 1 — Single Character MVP** | #1 #2 #3 #4 #5 #6 #7 #8 #9 #10 #17 #18 | 🔴 Not started |
| **Phase 2 — Multi-Character** | #11 #12 | 🔴 Not started |
| **Phase 3 — Gossip & RAG** | #13 #14 #15 | 🔴 Not started |
| **Phase 4 — Character Agency** | #16 | 🔴 Not started |

---

---

## PHASE 1 — Single Character MVP

---

### #1 · Project Setup
**GitHub Issue:** [#1](../../issues/1) — `Project setup: repo structure, CI skeleton, env config`
**Design ref:** `docs/design.md` §17 Software Components, §18 Deployment Architecture
**Technical ref:** `docs/technical.md` — Folder Structure
**Labels:** `setup` `phase-1`
**Dev:** _unassigned_

#### Tasks
- [ ] Verify folder structure matches `docs/technical.md` spec (`services/`, `orchestrator/`, `tools/`, `configs/`, `tests/`, `docs/`)
- [ ] Copy `configs/.env.example` to `.env` and fill in real values
- [ ] Confirm Python version pinned (recommend 3.11+) and add `pyproject.toml` or `requirements.txt` per service
- [ ] Create `docker-compose.yml` with a container per service (all services expose health endpoint on their assigned port)
- [ ] Add GitHub Actions workflow: lint (ruff), type check (mypy), run tests on push to `main`
- [ ] Confirm all services start with `docker compose up` and respond to `GET /health`
- [ ] Copy design and technical documents into `docs/`

#### Notes
> _Add decisions, blockers, or deviations here._

---

### #2 · STT Service
**GitHub Issue:** [#2](../../issues/2) — `STT Service — Whisper transcription endpoint`
**Design ref:** `docs/design.md` §12 Voice Pipeline
**Technical ref:** `docs/technical.md` — Module 1: STT Service
**Labels:** `service` `phase-1` `stt`
**Dev:** _unassigned_

#### API Contract
```
POST /transcribe
Body:  { "audio": "<base64 WAV>" }
Response: { "text": "Hello there" }

GET /health
Response: { "status": "ok", "service": "stt" }
```

#### Tasks
- [ ] Install `faster-whisper` with CUDA support; select model size (start with `medium`, benchmark latency)
- [ ] Implement VAD (Voice Activity Detection) — filter silence before passing to Whisper
- [ ] Implement `POST /transcribe` — decode base64 audio → run Whisper → return text
- [ ] Handle edge cases: empty audio, very short clips, non-speech noise
- [ ] Write unit tests in `tests/stt/` — place sample WAV files and assert expected transcripts
- [ ] Run `tools/stt_tester.py tests/stt/` and confirm latency is acceptable (target: <2s for 10s clip)
- [ ] Document model choice and latency benchmark in Notes below
- [ ] Integration: confirm orchestrator can call `/transcribe` successfully

#### Notes
> _Whisper model selection tradeoff: `medium` is the recommended starting point per docs/technical.md. If latency exceeds 2s on GPU, try `small`. Record actual benchmark here._

---

### #3 · LLM Service
**GitHub Issue:** [#3](../../issues/3) — `LLM Service — Ollama chat endpoint`
**Design ref:** `docs/design.md` §12 Voice Pipeline, §5 Character System
**Technical ref:** `docs/technical.md` — Module 2: LLM Service
**Labels:** `service` `phase-1` `llm`
**Dev:** _unassigned_

#### API Contract
```
POST /chat
Body:  { "character": "captain", "message": "hello", "memory": [...] }
Response: { "reply": "Good afternoon." }

GET /health
Response: { "status": "ok", "service": "llm" }
```

#### Tasks
- [ ] Confirm Ollama is running on GPU instance and reachable from LLM service
- [ ] Implement prompt construction: inject `system_prompt` from character profile + memory array + user message
- [ ] Implement `POST /chat` — build prompt → call Ollama API → return reply text
- [ ] Choose and document base model (recommendation: 7B–13B per `docs/design.md` §13)
- [ ] Implement sentence-level streaming so TTS can start as soon as first sentence is ready
- [ ] Add safety: max token limit, timeout handling, graceful Ollama error response
- [ ] Test with Postman/curl without any voice hardware — confirm varied characters produce distinctly different replies to same message
- [ ] Integration: confirm orchestrator can chain STT → LLM successfully

#### Notes
> _Sentence streaming implementation detail: split LLM output on `.`, `!`, `?` boundaries and emit each sentence to TTS as it arrives. This is the primary latency optimisation per docs/technical.md._

---

### #4 · TTS Service
**GitHub Issue:** [#4](../../issues/4) — `TTS Service — OmniVoice audio generation endpoint`
**Design ref:** `docs/design.md` §12 Voice Pipeline
**Technical ref:** `docs/technical.md` — Module 3: TTS Service
**Labels:** `service` `phase-1` `tts`
**Dev:** _unassigned_

#### API Contract
```
POST /speak
Body:  { "voice": "captain", "text": "Good afternoon." }
Response: WAV binary (Content-Type: audio/wav)

GET /health
Response: { "status": "ok", "service": "tts" }
```

#### Tasks
- [ ] Configure OmniVoice with voice reference files in `configs/voices/` (start with `captain.wav`)
- [ ] Implement `POST /speak` — call OmniVoice → return WAV bytes
- [ ] Confirm sentence-level generation (no word-level TTS) — maintain voice quality per `docs/design.md` §12
- [ ] Run `tools/tts_tester.py --voice captain` benchmark — record generation time and GPU usage in Notes
- [ ] Test all available character voices and confirm distinctly different outputs
- [ ] Integration: confirm orchestrator can receive WAV from TTS and play back over SIP

#### Notes
> _Target latency: first audio should reach caller within ~3s of LLM first sentence. TTS is the second latency sink after LLM. Benchmark and record here._

---

### #5 · Character Service
**GitHub Issue:** [#5](../../issues/5) — `Character Service — JSON-driven character profiles`
**Design ref:** `docs/design.md` §5 Character System
**Technical ref:** `docs/technical.md` — Module 7: Character Service
**Labels:** `service` `phase-1` `characters`
**Dev:** _unassigned_

#### API Contract
```
GET /character/{name}
Response: { "name": "Captain", "voice": "captain.wav", "personality": "...", "knowledge_scope": "full", "gossip_factor": 0.2, "memory_depth": 50, "extension": "101", "system_prompt": "..." }

GET /characters
Response: [ { "name": "Captain", "extension": "101" }, ... ]

GET /health
Response: { "status": "ok", "service": "characters" }
```

#### Tasks
- [ ] Implement `GET /character/{name}` — load from `configs/characters/{name}.json`
- [ ] Implement `GET /characters` — list all available character names and their extensions
- [ ] Validate character JSON against schema on load (name, voice, personality, knowledge_scope, gossip_factor, memory_depth required)
- [ ] Add `tools/character_editor.py` stub — CLI to create/edit character JSON files
- [ ] Create Phase 1 character: Captain (`configs/characters/captain.json` — already seeded, review and expand)
- [ ] Integration: confirm LLM service loads `system_prompt` correctly from Character Service

#### Notes
> _Characters are data, not code — per docs/technical.md Module 7. Future characters only require a new JSON file and a voice reference WAV._

---

### #6 · Memory Service
**GitHub Issue:** [#6](../../issues/6) — `Memory Service — Store and retrieve conversation history`
**Design ref:** `docs/design.md` §6 Memory Architecture
**Technical ref:** `docs/technical.md` — Module 4: Memory Service
**Labels:** `service` `phase-1` `memory`
**Dev:** _unassigned_

#### API Contract
```
POST /memory/store
Body:  { "caller": "Alex", "character": "Captain", "summary": "Discussed first skydive", "topics": [...], "sentiment": "positive", "full_transcript": "..." }
Response: { "id": "<uuid>", "stored": true }

GET /memory/user/{name}
Response: { "history": [ { "character": "Captain", "summary": "...", "timestamp": "..." }, ... ] }

GET /memory/user/{name}?character=Captain
Response: filtered history for specific character

GET /memory/users
Response: list of all known callers

GET /health
Response: { "status": "ok", "service": "memory" }
```

#### Tasks
- [ ] Choose DB engine: SQLite for Phase 1 (configured via `MEMORY_DB_URL` in `.env`)
- [ ] Implement schema: `calls` table (id, timestamp, caller, character, summary, topics, sentiment, transcript)
- [ ] Implement `POST /memory/store`
- [ ] Implement `GET /memory/user/{name}` with optional `?character=` filter
- [ ] Implement `GET /memory/users` for memory browser tool
- [ ] Write migration script for schema changes
- [ ] Verify `tools/memory_browser.py` works against live service
- [ ] **No LLM calls in this service** — pure data layer per docs/technical.md
- [ ] Integration: confirm orchestrator fetches memory before each LLM call

#### Notes
> _Memory retention policy is an open question per docs/design.md §22. For Phase 1: retain all. Add a `retention_days` config for Phase 2._

---

### #7 · Conversation Orchestrator
**GitHub Issue:** [#7](../../issues/7) — `Conversation Orchestrator — Call flow pipeline`
**Design ref:** `docs/design.md` §17 Software Components
**Technical ref:** `docs/technical.md` — Recommended Architecture (Orchestrator)
**Labels:** `orchestrator` `phase-1`
**Dev:** _unassigned_

#### Pipeline
```
audio → STT /transcribe → Memory GET /memory/user/{name} → LLM /chat → TTS /speak → WAV output
```

#### Tasks
- [ ] Implement call session state (caller ID, character, conversation history for current call)
- [ ] Implement pipeline step 1: send audio to STT, receive transcript
- [ ] Implement pipeline step 2: fetch memory for caller + character from Memory Service
- [ ] Implement pipeline step 3: send character + message + memory to LLM, receive reply
- [ ] Implement pipeline step 4: send voice + reply text to TTS, receive WAV
- [ ] Implement pipeline step 5: stream WAV audio back to SIP layer
- [ ] After call ends: POST to Memory Service to store summary + transcript
- [ ] Implement timeout and error handling per step (if STT fails, ask caller to repeat; if LLM fails, play hold audio)
- [ ] Keep orchestrator **thin** — no business logic, no prompt construction (delegate to LLM service)
- [ ] Integration: full end-to-end test — microphone input → text output (voice integration in #9)

#### Notes
> _The orchestrator's only job is coordination per docs/technical.md. All intelligence lives in the individual services._

---

### #8 · GPU Manager Service
**GitHub Issue:** [#8](../../issues/8) — `GPU Manager Service — Cloud GPU lifecycle controller`
**Design ref:** `docs/design.md` §10 GPU Infrastructure Strategy, §18 Deployment Architecture
**Technical ref:** `docs/technical.md` — Module 8: GPU Manager
**Labels:** `service` `phase-1` `infrastructure`
**Dev:** _unassigned_

#### API Contract
```
POST /gpu/start
Response: { "status": "starting", "eta_seconds": 20 }

POST /gpu/stop
Response: { "status": "stopping" }

GET /gpu/status
Response: { "status": "off|starting|active|idle|stopping", "uptime_seconds": 120, "cooldown_remaining": 580 }
```

#### GPU Lifecycle
```
OFF → STARTING (10–20s) → ACTIVE → IDLE (no calls) → [cooldown 10min] → OFF
```

#### Tasks
- [ ] Choose GPU provider (RunPod recommended — configure via `GPU_PROVIDER` in `.env`)
- [ ] Implement `POST /gpu/start` — call provider API to spin up RTX 4090 instance
- [ ] Implement `POST /gpu/stop` — call provider API to stop instance
- [ ] Implement `GET /gpu/status` — return current lifecycle state + cooldown timer
- [ ] Implement 10-minute cooldown timer (reset on each new call, stop GPU after idle)
- [ ] Raspberry Pi should **only** talk to GPU Manager — other services remain unaware of infrastructure per docs/technical.md
- [ ] Test: confirm GPU starts in under 30s (acceptable per docs/design.md §11)
- [ ] Implement `tools/gpu_dashboard.py` to show live status

#### Notes
> _Target GPU: RTX 4090 class (€0.30–€0.80/hour). Avoid H100/A100 — not cost-effective for voice workloads per docs/design.md §10._

---

### #9 · SIP / Telephony Integration
**GitHub Issue:** [#9](../../issues/9) — `SIP / Telephony integration — Raspberry Pi audio bridge`
**Design ref:** `docs/design.md` §8 Telephony Architecture, §9 Compute Architecture
**Technical ref:** `docs/technical.md` — (telephony layer)
**Labels:** `telephony` `phase-1` `hardware`
**Dev:** _unassigned_

#### Tasks
- [ ] Install and configure SIP stack on Raspberry Pi (recommend `pjsip` or `baresip`)
- [ ] Configure Internet Phone Adapter — assign extension `101` to Captain
- [ ] Verify incoming call is received by Pi SIP stack
- [ ] Implement audio capture: stream incoming call audio to orchestrator as base64 WAV
- [ ] Implement audio playback: receive WAV from orchestrator and play back over SIP
- [ ] Implement VAD-triggered send: only send audio when caller is speaking (reduce STT load)
- [ ] Test full audio loop: speak → Pi → STT → LLM → TTS → Pi → phone earpiece
- [ ] Confirm local-only network — no public telecom infrastructure per docs/design.md §8

#### Notes
> _System must function entirely inside the local event network. No public SIP trunk required._

---

### #10 · Startup Latency UX
**GitHub Issue:** [#10](../../issues/10) — `Startup latency UX — Ring tone + character intro during GPU boot`
**Design ref:** `docs/design.md` §11 Startup & Latency Management
**Technical ref:** `docs/technical.md` — (orchestration/latency)
**Labels:** `ux` `phase-1`
**Dev:** _unassigned_

#### Cold Start Flow
```
Incoming call
→ Ring tone plays (standard)
→ GPU Manager: POST /gpu/start
→ Character intro audio clip plays (pre-recorded, ~15–20s)
→ GPU finishes booting + services ready
→ Live conversation begins
```

#### Tasks
- [ ] Record intro audio clip for Captain (~15–20 seconds, covers GPU boot window)
  - Example: *"[phone click] Ah, someone's calling the drop zone... give me just a moment, the weather's been something today..."*
- [ ] Store intro clips in `configs/intro/captain_intro.wav`
- [ ] Implement in Pi/orchestrator: trigger GPU start on call arrival, play intro clip, wait for GPU ready, begin conversation
- [ ] Measure actual cold start time and confirm intro clip covers it (target: 10–30s per design doc)
- [ ] Handle edge case: GPU already warm (skip intro, go directly to conversation)
- [ ] Test the full cold-start flow with real hardware

#### Notes
> _Docs/design.md §11: "Hide startup latency entirely through narrative design." The goal is zero perceived wait — caller should feel the character is "just a bit busy", not that the system is loading._

---

### #17 · Developer Tooling
**GitHub Issue:** [#17](../../issues/17) — `Developer tooling — Per-service test harnesses`
**Design ref:** `docs/design.md` §21 Development Roadmap
**Technical ref:** `docs/technical.md` — Development Environment
**Labels:** `tooling` `phase-1`
**Dev:** _unassigned_

#### Tasks
- [ ] `tools/stt_tester.py` — drop WAV files in `tests/stt/`, verify transcripts (stub exists)
- [ ] `tools/tts_tester.py` — benchmark generation time, latency, GPU usage (stub exists)
- [ ] `tools/memory_browser.py` — list users, browse history (stub exists)
- [ ] `tools/gpu_dashboard.py` — show GPU lifecycle status (stub exists)
- [ ] `tools/retrieval_tester.py` — test vector search queries (create in Phase 3)
- [ ] `tools/gossip_tester.py` — send facts, inspect rumour output (create in Phase 3)
- [ ] `tools/character_editor.py` — CLI to create/edit character JSON files
- [ ] Confirm every tool runs in isolation without full stack (pass `--url` flag to override service endpoints)
- [ ] Add `README` to `tools/` explaining each tool

#### Notes
> _Per docs/technical.md: "These tools become invaluable once you have multiple characters and hundreds of calls stored." Build them early._

---

### #18 · Data Model
**GitHub Issue:** [#18](../../issues/18) — `Data model — Define DB schema and migration strategy`
**Design ref:** `docs/design.md` §16 Data Model
**Technical ref:** `docs/technical.md` — Module 4: Memory Service
**Labels:** `data` `phase-1`
**Dev:** _unassigned_

#### Schema (from design doc §16)

```sql
-- Users
CREATE TABLE users (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    first_seen TIMESTAMP,
    call_count INTEGER DEFAULT 0
);

-- Calls
CREATE TABLE calls (
    id TEXT PRIMARY KEY,
    user_id TEXT REFERENCES users(id),
    character TEXT NOT NULL,
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    full_transcript TEXT,
    summary TEXT,
    topics TEXT,      -- JSON array
    sentiment TEXT,   -- positive / neutral / negative
    event_id TEXT
);

-- Characters (static reference, also lives in JSON files)
CREATE TABLE characters (
    name TEXT PRIMARY KEY,
    voice TEXT,
    knowledge_scope TEXT,
    gossip_factor REAL,
    memory_depth INTEGER
);

-- Memories (processed facts from calls)
CREATE TABLE memories (
    id TEXT PRIMARY KEY,
    call_id TEXT REFERENCES calls(id),
    character TEXT,
    user_id TEXT,
    fact TEXT,
    is_rumour BOOLEAN DEFAULT 0,
    emotional_tag TEXT,
    created_at TIMESTAMP
);

-- Relationships
CREATE TABLE relationships (
    a_type TEXT,    -- 'user' or 'character'
    a_id TEXT,
    b_type TEXT,
    b_id TEXT,
    relationship_note TEXT,
    strength REAL DEFAULT 0.5,
    updated_at TIMESTAMP,
    PRIMARY KEY (a_type, a_id, b_type, b_id)
);
```

#### Tasks
- [ ] Finalise schema with team — confirm column names, types, and foreign keys
- [ ] Create migration scripts in `services/memory/migrations/`
- [ ] Implement schema creation on Memory Service startup (SQLite for Phase 1)
- [ ] Document migration strategy for Phase 2 (SQLite → Postgres)
- [ ] Write at least 3 seed records per table for local dev/testing
- [ ] Document open question: memory retention policy (see design doc §22)

#### Notes
> _Phase 1 uses SQLite for simplicity. Phase 2 upgrade path: set `MEMORY_DB_URL=postgresql://...` in `.env` — no code changes required if SQLAlchemy is used._

---

---

## PHASE 2 — Multi-Character

---

### #11 · Multi-Character Support
**GitHub Issue:** [#11](../../issues/11) — `Multi-character support — Character selection by dialled number`
**Design ref:** `docs/design.md` §5 Character System
**Technical ref:** `docs/technical.md` — Module 7: Character Service
**Labels:** `feature` `phase-2` `characters`
**Dev:** _unassigned_

#### Tasks
- [ ] Map SIP extensions to character names in `configs/characters/*.json` (`extension` field)
- [ ] Update SIP/telephony layer to pass dialled extension to orchestrator
- [ ] Update orchestrator to load character profile by extension before starting pipeline
- [ ] Create at least 2 additional characters (beyond Captain) with distinct personalities and voices
- [ ] Test: call each extension and confirm distinctly different character behaviour
- [ ] Update `tools/character_editor.py` to support adding new characters with extension assignment

#### Notes
> _Each new character requires: a JSON file in `configs/characters/`, a voice reference WAV in `configs/voices/`, and a pre-recorded intro clip in `configs/intro/`._

---

### #12 · Shared Memory — Cross-Character Awareness
**GitHub Issue:** [#12](../../issues/12) — `Shared memory — Cross-character awareness`
**Design ref:** `docs/design.md` §6 Memory Architecture, §7 Gossip System
**Technical ref:** `docs/technical.md` — Module 4: Memory Service
**Labels:** `feature` `phase-2` `memory`
**Dev:** _unassigned_

#### Tasks
- [ ] Define access permission model: `knowledge_scope` field in character JSON (`full`, `shared`, `isolated`)
- [ ] Update Memory Service: when character has `knowledge_scope=shared`, include summaries from other characters in `GET /memory/user/{name}` response
- [ ] Add memory depth limit: respect `memory_depth` from character profile (default: 50 entries)
- [ ] Test: Character A talks to Alex about the lighthouse → Character B (shared scope) references the lighthouse in a separate call
- [ ] Confirm `knowledge_scope=isolated` characters cannot see other characters' conversations

#### Notes
> _Cross-character memory is the foundation of the gossip system (Phase 3). Get the data pipeline right here before adding the personality-filter layer._

---

---

## PHASE 3 — Gossip & RAG

---

### #13 · Gossip Engine
**GitHub Issue:** [#13](../../issues/13) — `Gossip Engine — Fact-to-rumour transformation pipeline`
**Design ref:** `docs/design.md` §7 Gossip System
**Technical ref:** `docs/technical.md` — Module 6: Gossip Engine
**Labels:** `service` `phase-3` `gossip`
**Dev:** _unassigned_

#### API Contract
```
POST /gossip
Body:  { "character": "Mechanic", "fact": "Alex asked about the lighthouse" }
Response: { "rumour": "Alex seems oddly interested in the lighthouse." }
```

#### Tasks
- [ ] Implement `POST /gossip` — call LLM Service with fact + character personality filter to generate rumour
- [ ] Each character should produce a distinctly different rumour from the same fact (see design doc §7 examples)
- [ ] Store generated rumours in Memory Service as `is_rumour=true` memories
- [ ] Implement gossip propagation: after a call ends, trigger gossip for relevant characters
- [ ] Define gossip rate: respect `gossip_factor` from character profile (0.0 = never gossips, 1.0 = always gossips)
- [ ] Create `tools/gossip_tester.py` — input facts, inspect rumour output per character
- [ ] Optional Phase 3+: scheduled background job that propagates gossip between characters during idle periods

#### Notes
> _Docs/design.md §7: "Information passes through personality filters." The Gossip Engine is what creates the feeling of a living social world rather than isolated AI chatbots._

---

### #14 · Retrieval Service (RAG)
**GitHub Issue:** [#14](../../issues/14) — `Retrieval Service — RAG pipeline for event knowledge`
**Design ref:** `docs/design.md` §13 Retrieval-Augmented Knowledge System, §14 Event-Specific Knowledge
**Technical ref:** `docs/technical.md` — Module 5: Retrieval Service
**Labels:** `service` `phase-3` `retrieval`
**Dev:** _unassigned_

#### API Contract
```
POST /retrieve
Body:  { "query": "wind conditions", "character": "captain", "top_k": 3 }
Response: { "documents": [ { "content": "...", "source": "schedule.pdf", "score": 0.87 }, ... ] }

POST /index
Body:  { "source": "schedule.pdf", "content": "..." }
Response: { "indexed": true }
```

#### Tasks
- [ ] Choose vector DB backend: Chroma (simplest for Phase 3), FAISS, or Qdrant — configure via `VECTOR_DB_BACKEND` in `.env`
- [ ] Choose embedding model (recommendation: `all-MiniLM-L6-v2` per configs)
- [ ] Implement `POST /index` — embed and store a document chunk
- [ ] Implement `POST /retrieve` — embed query, vector search, return top-k chunks
- [ ] Build indexing pipeline: load PDFs/schedules/notes from `configs/event/`, chunk and index on startup
- [ ] Update LLM Service: inject retrieved documents into prompt before LLM call
- [ ] Respect `knowledge_filter` in character profile — filter retrieval by allowed topics
- [ ] Create `tools/retrieval_tester.py` — test queries against indexed documents
- [ ] Test: ask Captain about the jump schedule → confirm event data appears in response

#### Notes
> _Swappable backend design is important per docs/technical.md Module 5. All vector DB calls should go through a common interface class so switching from Chroma to Qdrant requires only config changes._

---

### #15 · Event Service
**GitHub Issue:** [#15](../../issues/15) — `Event Service — Single source of truth for event context`
**Design ref:** `docs/design.md` §14 Event-Specific Knowledge
**Technical ref:** `docs/technical.md` — One Additional Module: Event Context Service
**Labels:** `service` `phase-3` `event`
**Dev:** _unassigned_

#### API Contract
```
GET /event/current
Response: {
  "name": "Skydive Weekend 2025",
  "location": "Drop Zone Noord",
  "schedule": [...],
  "weather": { "wind_kph": 15, "conditions": "clear" },
  "announcements": [...],
  "participants": [...]
}
```

#### Tasks
- [ ] Implement `GET /event/current` — serve event data from `configs/event/current.json`
- [ ] Create `configs/event/current.json` schema and example for skydiving event
- [ ] Include: event name, location, schedule, weather, announcements, participant count, running jokes
- [ ] Each character fetches the same event data but interprets it through their personality (handled at LLM level)
- [ ] Implement hot-reload: event data can be updated mid-event without restarting the service
- [ ] Update Character Service: inject event context into system prompt when character calls `/event/current`

#### Notes
> _Docs/technical.md: "This prevents event knowledge from becoming tangled inside prompts, memories, or retrieval logic." Event Service is the canonical truth; characters distort it._

---

---

## PHASE 4 — Character Agency

---

### #16 · Outbound Calls
**GitHub Issue:** [#16](../../issues/16) — `Outbound calls — Character-initiated phone calls`
**Design ref:** `docs/design.md` §15 Outbound Calls & Character Agency
**Technical ref:** `docs/technical.md` — (telephony layer)
**Labels:** `feature` `phase-4` `telephony`
**Dev:** _unassigned_

#### Tasks
- [ ] Define trigger conditions: inactivity timer, narrative condition, previous relationship depth
- [ ] Implement outbound call initiation from Pi SIP stack
- [ ] Generate opening line: character-specific motivated reason for calling (avoid random calls)
- [ ] Implement caller selection: who should a character call based on memory and relationships?
- [ ] Add opt-out mechanism: callers should be able to say "please don't call me" and have it respected
- [ ] Test: leave phone idle → character initiates call → opening line references previous conversation
- [ ] Tune trigger conditions to feel motivated, not intrusive

#### Notes
> _Docs/design.md §15: "Outbound calls should feel motivated." Example opener: "I've been thinking about what you said earlier." Random calls will break the illusion._

---

---

## New Tickets

> _When a ticket is created during development, add it here and open a GitHub Issue._

| # | Title | Phase | Opened By | Date | Linked Issue |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

---

*Document maintained by the mAi Town development team.*
*Last schema update: 2026-06-22 (initial creation)*
