Below is a consolidated project document based on everything we've discussed. I've structured it as a living design document that can evolve as the project matures.
Writing
AI Phone Characters Installation
System Design & Development Document
Version 1.0
Table of Contents
Executive Summary
Project Vision
Core User Experience
First Deployment: Skydiving Event
Character System
Memory Architecture
Gossip System
Telephony Architecture
Compute Architecture
GPU Infrastructure Strategy
Startup & Latency Management
Voice Pipeline
Retrieval-Augmented Knowledge System
Event-Specific Knowledge
Outbound Calls & Character Agency
Data Model
Software Components
Deployment Architecture
Cost Estimates
Future Expansion
Development Roadmap
Open Questions
1. Executive Summary
The project is an interactive AI installation built around a physical telephone.
Visitors can call various AI-powered characters, each with:
Unique personality
Unique voice
Individual memories
Shared social awareness
Knowledge of the event environment
The system is designed to feel less like a chatbot and more like a living social entity that exists within the event.
The installation combines:
Speech recognition
LLM-based dialogue
Voice synthesis
Persistent memory
Character-to-character information exchange
The long-term goal is to create the illusion of a social ecosystem rather than individual AI assistants.
2. Project Vision
Core principle:
The phone is not a utility.
The phone is a portal into a living social world.
Characters should:
Remember visitors
Discuss previous conversations
Form opinions
Gossip
Reference event happenings
React to time and activity
Visitors should feel:
"I am talking to someone who exists here."
rather than:
"I am using an AI."
3. Core User Experience
Visitor sees physical phone.
Visitor dials character.
Phone rings.
Character answers.
Conversation begins.
Character may:
Remember previous conversations
Reference earlier visitors
Mention event happenings
Share rumors
Continue previous storylines
Over time:
The world develops continuity.
4. First Deployment: Skydiving Event
Environment characteristics:
Strong emotional experiences
Natural downtime
Repeated visitors
Shared social environment
Ideal interaction moments:
Before jumps
Between jumps
After jumps
Characters should act as:
Observers
Storytellers
Philosophers
Gossipers
Not assistants.
The phone becomes:
A shared memory object for the event.
5. Character System
Each character has:
Name
Voice reference
System prompt
Personality profile
Memory access permissions
Gossip style
Knowledge scope
Stored in:
characters.json
Example:
{ "name": "Captain", "voice": "captain.wav", "personality": "...", "memory_scope": "shared" }
6. Memory Architecture
Important principle:
LLMs do not remember.
The system remembers.
Characters interpret memory.
Memory consists of:
Full transcript
Conversation summary
Topics
Sentiment
Character interactions
Event references
Memory storage should remain external.
7. Gossip System
Most unique feature.
Characters do not share raw information.
Instead:
Information passes through personality filters.
Example:
Fact:
"Alex asked about the lighthouse."
Character A:
"Alex seemed interested in the lighthouse."
Character B:
"Alex was obsessed with the lighthouse."
Character C:
"Someone suspicious asked about the lighthouse."
Result:
Emergent storytelling.
8. Telephony Architecture
Hardware:
Old-school telephone
Internet Phone Adapter
Local SIP network
No public telecom infrastructure required.
System functions entirely inside local event network.
Benefits:
No telecom costs
Simplified deployment
Full control
9. Compute Architecture
Lightweight Node:
Raspberry Pi
Responsibilities:
SIP
Audio routing
Character selection
Startup audio
GPU orchestration
Heavy Compute:
Cloud GPU
Responsibilities:
LLM
Whisper
OmniVoice
Memory processing
10. GPU Infrastructure Strategy
Target GPU:
RTX 4090 class cloud instances.
Reasons:
Best performance/cost ratio
Sufficient for voice workloads
Fast startup
Avoid:
H100
A100
Not cost effective for current requirements.
11. Startup & Latency Management
Goal:
Hide startup latency entirely.
Flow:
Call arrives → Ring tone → Character intro → GPU boots → Conversation starts
Expected startup:
10–20 seconds
Acceptable startup:
20–30 seconds
Cold start hidden through narrative design.
12. Voice Pipeline
Input:
Whisper
Processing:
Ollama LLM
Output:
OmniVoice
Pipeline:
Speech → Whisper → LLM → Sentence streaming → OmniVoice → Audio output
TTS generated per sentence.
No word-level TTS.
Reason:
Maintains voice quality.
13. Retrieval-Augmented Knowledge System
Purpose:
Inject event-specific information.
Sources:
PDFs
Schedules
Notes
Event documentation
Process:
Documents → Embeddings → Vector database → Retrieval → Prompt injection
Recommended model size:
7B–13B
Reason:
Best latency/intelligence balance.
14. Event-Specific Knowledge
Examples:
Skydiving schedule
Event history
Safety information
Participant stories
Running jokes
Characters can selectively know:
Everything
Specific subsets
Distorted versions
15. Outbound Calls & Character Agency
Optional advanced feature.
Characters may initiate calls.
Conditions:
Long inactivity
Narrative reason
Previous relationship
Avoid random calls.
Outbound calls should feel motivated.
Example:
"I've been thinking about what you said earlier."
16. Data Model
Users
Name
Call history
Preferences
Calls
Timestamp
Transcript
Summary
Topics
Characters
Personality
Voice
Knowledge
Memories
Facts
Rumors
Emotional tags
Relationships
User ↔ Character
Character ↔ Character
17. Software Components
Core Services
Call Manager
Character Manager
Memory Service
Retrieval Service
Gossip Engine
GPU Controller
Conversation Engine
Voice Engine
Analytics Service
18. Deployment Architecture
Raspberry Pi
Always Running:
SIP
Audio
Control logic
Cloud GPU
On Demand:
Ollama
Whisper
OmniVoice
Lifecycle:
OFF → STARTING → ACTIVE → IDLE → OFF
Cooldown:
10 minutes
19. Cost Estimates
Expected usage:
30 calls/day
Estimated cloud usage:
1–3 GPU hours/day
Estimated RTX 4090 costs:
€0.30–€0.80/hour
Expected event cost:
€10–€50 total
For typical multi-day events.
20. Future Expansion
Possible additions:
Multiple phones
Character factions
Character rivalries
SMS messages
Environmental sensors
Weather awareness
Location awareness
Multi-event persistent universe
21. Development Roadmap
Phase 1
Single phone
Single character
Basic memory
Phase 2
Multiple characters
Shared memory
Phase 3
Gossip system
Event retrieval
Phase 4
Outbound calls
Phase 5
Multi-event continuity
22. Open Questions
Memory retention policy
How much should characters forget?
How often should gossip spread?
Should memories become distorted over time?
Can characters lie intentionally?
Can visitors influence character relationships?
Should characters remember across multiple events?
Should there be hidden storylines only discoverable through multiple characters?
Final Design Philosophy
The project should not optimize for AI intelligence.
The project should optimize for:
Presence.
A visitor should leave with the feeling that:
"The phone knew things it shouldn't know."
and
"The characters seem to have lives when nobody is calling."
That feeling is ultimately more valuable than model size, latency benchmarks, or technical sophistication.
The system succeeds when visitors start discussing the characters with each other as if they are real people.
This document gives you a solid v1 architecture. The next document I'd create would be a technical implementation specification with exact services, APIs, database schema, folder structure, Docker containers, GPU lifecycle controller, memory pipeline, and character JSON definitions so development can start immediately from a blueprint.