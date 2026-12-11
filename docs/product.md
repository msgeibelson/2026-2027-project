# Product brief

## Problem
Fashion discovery is fragmented and closet inventory creates too much work. Build a stylist that learns naturally over conversation and helps users style what they own and discover useful new pieces.

## Target user
Fashion-interested adults who want personalized advice without a labor-intensive setup. First research: test with consenting family/friends with differing tastes and fit preferences.

## Core loop
Chat or optionally onboard → receive advice and original visual outfit ideas → save looks in folders → give feedback → update user-controlled profile → improve future suggestions.

## Scope and acceptance criteria
- Optional style and fit profile: brand, aesthetic, lifestyle, budget, fit and silhouettes, frame (self-described), owned pieces. No mandatory body photo or full closet inventory.
- Persistent chat: model can retrieve user-approved facts and recent messages; test recall across new sessions.
- Memory: distinguish confirmed owned item, desired item, enduring preference, one-off occasion, and uncertain inference. Ask before storing ambiguous or sensitive facts; enable edits/deletion. Never assume user owns something just because it appears in inspiration.
- Visual inspiration: generate original outfit imagery from text descriptions, label AI-generated images, avoid recreating specific third-party photos. Illustrations are not guaranteed virtual try-on or sizing predictions.
- Lookbook: create, rename, delete folders; save, move, delete looks; retrieve a chosen folder as AI context. Keep provenance for every image.
- Shopping: only actual catalog records from permitted sources; show link, verified price/availability timestamp where available. Generated outfits are not product photos.
- Fit: support user-defined styling goals and comfort; never prescribe clothing based on rigid body-type rules. Optional photo/measurements only with meaningful consent and deletion.

## Milestones
1. Local persistent interface (this starter).
2. Authenticated user accounts, AI text/image chat, structured memory with corrections.
3. Image generation, storage, lookbook integration and folder retrieval.
4. Authorized product catalog and filters, explainable personalized ranking.
5. Testing, deployment, privacy controls, spend limits and evaluation.

## Image policy
Do not scrape social platforms or bundle unlicensed images. Use original generated imagery, owned or permitted user uploads, public-domain/appropriately licensed assets, and authorized retailer feeds. Retain source, license/permission, model/prompt metadata where applicable and timestamps. User attestations are not proof of rights. Fair use is case-specific; generation is not a guarantee against infringement. Review actual source terms before release.
