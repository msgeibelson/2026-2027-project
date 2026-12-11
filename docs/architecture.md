# Architecture

## Current
React browser UI → Vite local API proxy → FastAPI → SQLite. Profile is a JSON document, folders and looks are relational, and chat messages persist. This is intentionally single-user and contains no API credentials. Uploaded files are stored as data URLs in SQLite for the prototype; production will use private object storage and validated file decoding.

## Planned
React → authenticated API → AI orchestrator → memory retrieval, multimodal model, generation service, product search. Store structured profiles, memory facts (source, confidence, status, timestamps), wardrobe items, conversations/messages, folders, looks, look-folder associations, image assets and feedback in PostgreSQL. Use private object storage for image files. Enforce per-user access on every operation. Separate observed facts from model suggestions. Use server-side keys, rate limits, cost caps and delete/export controls. Add vector retrieval when the basic memory system is reliable.
