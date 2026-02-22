# learn-provenance-summarizer
> **GitHub Description:** Verifiable summarization engine that grounds LLM-generated claims in traceable evidence snippets with multi-document provenance.

Verifiable, evidence-backed summarization for complex documents and conversations.

## Purpose
Evidence-backed summarization with grounded claims.

## Infographic Prompt
> **Prompt:** Generate a professional infographic for 'Provenance Summarizer', a tool for verifiable LLM summarization. Visualize the claim-to-evidence flow: Input context -> Retrieve snippets -> Generate claims -> Verify claims against evidence -> Final report with citations. Highlight a claim being verified with multiple evidence snippets.

## MVP Scope
- **Must-have:** Summarization with citation mapping, evidence viewer UI, exportable PDF report.
- **Nice-to-have:** Cross-document synthesis, faithfullness scoring (G-Eval).

## Quickstart
```bash
docker compose up -d
python -m backend.main summarize --doc-id doc-123
```
