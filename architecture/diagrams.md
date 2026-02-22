# Architecture Diagrams - learn-provenance-summarizer

## Verification Flow

```mermaid
flowchart TD
  IN[Input Context\nDocs/Logs]
    --> RET[Retrieve\nSelect relevant snippets]
    --> GEN[Generate\nDraft claims + summaries]
    --> VER[Verify\nGround claims in evidence]
    --> REP[Output\nReport with citations]
```

## Evidence Model

```mermaid
flowchart TD
  Claim[Claim\n\"Agent p95 latency spike\"]
    --> Ref[Evidence Refs\nIDs + Line Ranges]
    --> Snip[Snippets\nTrace raw data]
    --> Rep[Report\nFormatted summary]
```

## UI Screen Flow

```mermaid
flowchart LR
  S1[Claims List\nHigh-level findings] --> S2[Evidence View\nSplit screen with origin docs]
  S2 --> S3[Export\nPDF/JSON with citations]
```
