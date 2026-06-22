I think that's exactly the right approach for this project.
What you're building is actually closer to a distributed system than a single application. If you keep everything in one Python process, development will become painful very quickly because you'll constantly be asking:
Is Whisper causing the issue?
Is Ollama causing the issue?
Is OmniVoice causing the issue?
Is memory retrieval broken?
Is the SIP phone layer causing latency?
Instead, I would design everything as independent services with clean APIs from day one.
┌──────────────────┐
                    │   Phone System    │
                    │  (SIP / Pi)       │
                    └─────────┬────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │ Conversation Orchestrator│
                 └─────┬─────┬─────┬───────┘
                       │     │     │
                       │     │     │
                       ▼     ▼     ▼

                STT API   LLM API   TTS API
               Service   Service   Service

                       │
                       ▼

                 Memory API

                       │
                       ▼

                Retrieval API

                       │
                       ▼

                 Gossip API
Recommended Architecture
Plain text
The orchestrator becomes extremely thin.
Its job is only:
Python
audio
 -> STT
 -> Memory Lookup
 -> LLM
 -> TTS
 -> playback
Nothing more.
Module 1: STT Service
Responsible for:
microphone input processing
VAD
Whisper transcription
API:
Http
POST /transcribe
Request:
JSON
{
  "audio": "wav data"
}
Response:
JSON
{
  "text": "Hello there"
}
You can completely test this service without any phone hardware.
Create:
Plain text
tests/stt/
Drop WAV files in.
Verify transcripts.
Module 2: LLM Service
Responsible for:
prompt construction
conversation management
character personality
API:
Http
POST /chat
Request:
JSON
{
  "character": "captain",
  "message": "hello",
  "memory": [...]
}
Response:
JSON
{
  "reply": "Good afternoon."
}
Can be tested entirely from Postman.
No voice needed.
Module 3: TTS Service
Responsible for:
OmniVoice
audio generation
API:
Http
POST /speak
Request:
JSON
{
  "voice": "captain",
  "text": "Good afternoon."
}
Response:
Plain text
WAV
This service should have its own benchmark tool.
Plain text
tts_test.py
Measure:
generation time
latency
GPU usage
without involving any other component.
Module 4: Memory Service
Most important long-term module.
Responsible for:
storing conversations
summaries
caller profiles
API:
Http
POST /memory/store
JSON
{
  "caller": "Alex",
  "character": "Captain",
  "summary": "Discussed first skydive"
}
Http
GET /memory/user/Alex
Returns:
JSON
{
  "history": [...]
}
No LLM required.
Pure data layer.
Module 5: Retrieval Service
Responsible for:
embeddings
vector search
event documents
API:
Http
POST /retrieve
Request:
JSON
{
  "query": "wind conditions"
}
Response:
JSON
{
  "documents": [...]
}
This lets you swap:
FAISS
Chroma
Qdrant
without touching the rest of the system.
Module 6: Gossip Engine
My favorite part.
Responsible for:
Plain text
fact
→ interpretation
→ rumor
API:
Http
POST /gossip
Request:
JSON
{
  "character": "Mechanic",
  "fact": "Alex asked about the lighthouse"
}
Response:
JSON
{
  "rumor": "Alex seems oddly interested in the lighthouse."
}
Later this could even become a scheduled background job.
Module 7: Character Service
Instead of putting everything in prompts.
Create:
Plain text
characters/
Example:
JSON
{
  "name": "Captain",
  "voice": "captain.wav",
  "personality": "...",
  "knowledge_scope": "full",
  "gossip_factor": 0.2,
  "memory_depth": 50
}
Then expose:
Http
GET /character/captain
Now characters become data.
Not code.
Module 8: GPU Manager
For the cloud deployment.
Responsible for:
starting GPU
stopping GPU
cooldown timer
API:
Http
POST /gpu/start
POST /gpu/stop
GET  /gpu/status
The Pi only talks to this service.
Everything else stays unaware of infrastructure.
Development Environment
I would create a dedicated test application for every module.
Example:
Plain text
tools/

stt_tester.py
tts_tester.py
memory_browser.py
retrieval_tester.py
gossip_tester.py
character_editor.py
gpu_dashboard.py
These tools become invaluable once you have multiple characters and hundreds of calls stored.
Folder Structure
Plain text
project/

services/
│
├── stt/
├── tts/
├── llm/
├── memory/
├── retrieval/
├── gossip/
├── characters/
└── gpu_manager/

orchestrator/

tools/

configs/

tests/

docs/
One Additional Module I Would Add
A dedicated Event Context Service.
Plain text
event_service
This becomes the source of truth for:
event schedule
weather
announcements
location info
participant information
API:
Http
GET /event/current
Then every character can retrieve the same event data while still interpreting it differently.
This prevents event knowledge from becoming tangled inside prompts, memories, or retrieval logic.
If I were starting this project tomorrow, I would actually build Memory Service, Character Service, and Event Service first—even before the phone hardware—because those three components define the "world" the characters live in. Whisper, Ollama, OmniVoice, SIP, and GPUs are ultimately replaceable implementation details, but the world model is what makes the installation unique.