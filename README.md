# Project Summary: AI Spiritual Knowledge Assistant

## Vision

Build an **AI-powered spiritual knowledge companion** trained on a large corpus (~1000+) of spiritual lecture transcripts.

Instead of manually searching through hundreds of talks, users can ask natural language questions and instantly receive grounded, context-aware responses based on the teachings.

This is not a generic chatbot.

This is a **specialized retrieval intelligence system for spiritual knowledge**.

---

# Core Problem

The knowledge corpus is large, mixed, and unstructured.

Lectures contain:

* scripture explanations
* philosophical teachings
* emotional guidance
* storytelling / Krishna lilas
* practical life advice
* devotional instructions
* audience interactions / Q&A

Example user queries may be very different:

### Direct lookup

> Summarize Bhagavad Gita Class 12

### Topic discovery

> Show lectures on chanting holy names

### Conceptual Q&A

> What does Maharaj say about anger?

### Emotional guidance

> I feel anxious and overwhelmed

### Scripture search

> Explain Bhagavad Gita 2.62

### Story retrieval

> Tell Krishna pastimes about compassion

### Recommendations

> Best lectures for beginners

Traditional keyword search fails because:

* same concepts appear in different wording
* emotional queries use human language while lectures use philosophical language
* topics overlap heavily
* transcripts are noisy and semantically mixed

---

# Solution

Build a **RAG-based multi-intent AI assistant** with intelligent retrieval.

High-level flow:

```text
User Query
   ↓
Query Understanding / Intent Classification
   ↓
Select Correct Retrieval Pipeline
   ↓
Retrieve Best Relevant Knowledge
   ↓
LLM Grounded Response Generation
   ↓
Source-backed Answer
```

---

# System Architecture

The system has 5 major layers.

---

# 1. Knowledge Layer

This is the foundation.

Raw inputs:

* transcript PDFs
* extracted text
* lecture metadata

Each lecture is transformed into structured knowledge.

## Lecture-level metadata

Describes the whole lecture:

Example:

```json
{
  "lecture_title": "...",
  "speaker_name": "...",
  "primary_topic": "...",
  "secondary_topics": [...],
  "emotional_topics": [...]
}
```

Used for:

* lecture discovery
* recommendations
* topic filtering

## Chunk-level metadata

Each lecture is semantically split into smaller knowledge units.

Example:

```json
{
  "chunk_id": "L01_C04",
  "text": "...",
  "chunk_summary": "...",
  "content_type": "emotional_guidance",
  "concepts": [...],
  "emotional_topics": [...],
  "scripture_refs": [...]
}
```

Used for:

* precise retrieval
* question answering
* scripture search
* emotional matching

---

# 2. Storage Layer

Two databases.

## Structured Metadata DB

Stores:

* lecture metadata
* chunk metadata
* taxonomy
* filters

Examples:

* MongoDB
* PostgreSQL

Used for:

* exact lookup
* topic filtering
* recommendations

## Vector Database

Stores:

* chunk embeddings
* metadata

Examples:

* Pinecone
* Qdrant
* Weaviate

Used for:
semantic retrieval.

---

# 3. Query Understanding Layer

This is the intelligence router.

User queries are classified.

Example intents:

```text
DIRECT_LOOKUP
TOPIC_SEARCH
CONCEPT_QA
EMOTIONAL_GUIDANCE
SCRIPTURE_LOOKUP
STORY_RETRIEVAL
RECOMMENDATION
COMPARATIVE_QUERY
```

Example:

User:

> I feel anxious

Output:

```json
{
  "intent": "EMOTIONAL_GUIDANCE",
  "emotion": "anxiety"
}
```

User:

> Summarize Bhagavatam class 12

Output:

```json
{
  "intent": "DIRECT_LOOKUP",
  "lecture_name": "Bhagavatam class 12"
}
```

This router decides which retrieval pipeline to use.

---

# 4. Retrieval Layer

This is the product moat.

Different query types need different retrieval strategies.

## A. Exact Lookup Pipeline

For:

```text
Summarize lecture X
```

Uses:
structured DB lookup.

No vector search needed.

## B. Topic Search Pipeline

For:

```text
Show lectures on chanting
```

Uses:

* metadata filtering
* keyword search
* semantic expansion

## C. Conceptual QA Pipeline

For:

```text
What does Maharaj say about anger?
```

Uses:

* vector search
* chunk retrieval
* reranking
* context expansion

## D. Emotional Guidance Pipeline

For:

```text
I feel lonely
```

Uses:

* emotion detection
* concept mapping
* emotionally relevant chunk retrieval

## E. Scripture Lookup Pipeline

For:

```text
Explain BG 2.62
```

Uses:
scripture reference filtering.

## F. Story Retrieval Pipeline

For:

```text
Tell Krishna stories
```

Uses:
content_type filtering.

---

# Retrieval Quality Improvements

Hybrid retrieval:

Combine:

* vector similarity
* BM25 keyword search
* metadata filtering

Reranking:
Initial top 30 → best top 5

Parent-child retrieval:
Retrieve exact chunk → expand surrounding context

Query rewriting:
Transform emotional queries into searchable spiritual concepts.

Example:

```text
I feel anxious
```

becomes:

```text
fear
restless mind
detachment
mental peace
```

---

# 5. Response Generation Layer

Retrieved context is passed to an LLM.

LLM responsibilities:

* synthesize relevant teachings
* answer naturally
* remain grounded in retrieved knowledge
* cite sources
* avoid hallucinations

Prompt policy:

* answer only from retrieved context
* if insufficient data → say so

---

# Product Development Phases

## Phase 1 — Knowledge Preparation

Build knowledge corpus.

Tasks:

* clean metadata
* semantic chunking
* chunk metadata extraction
* normalization
* validation
* structured storage

Deliverable:
AI-ready knowledge base.

## Phase 2 — Retrieval MVP

Support:

* direct lookup
* topic search
* concept QA

Deliverable:
basic working retrieval.

## Phase 3 — Query Router

Intent classification.

Deliverable:
multi-intent routing.

## Phase 4 — RAG Chatbot

LLM answer generation.

Deliverable:
working AI assistant.

## Phase 5 — Retrieval Intelligence Upgrade

Add:

* hybrid search
* reranking
* parent-child retrieval
* query rewriting

Deliverable:
high-quality retrieval.

## Phase 6 — Product UX

Frontend features:

* chat UI
* citations
* lecture cards
* source viewer
* summaries

## Phase 7 — Advanced Intelligence

Future:

* recommendations
* emotional support
* multi-turn memory
* personalization
* multilingual voice support

---

# Final Product Vision

This product becomes:

**A conversational AI interface for exploring spiritual wisdom, scriptures, emotional guidance, and devotional teachings at scale.**

In simple words:

**“Ask spiritual questions naturally, and get grounded answers from 1000+ authentic lectures instantly.”**
