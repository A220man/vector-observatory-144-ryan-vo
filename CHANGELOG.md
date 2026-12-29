# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.1 — REVERSE_VOCABULARY collision fix

Fixed REVERSE_VOCABULARY value collision in `backend/app/services/compression.py`. The dict comprehension `{v: k for k, v in CAVEMAN_VOCABULARY.items()}` was keeping only the last original term per compressed value. Updated to use `dict.setdefault()` to preserve the first term per value, improving the reverse mapping completeness from 335/373 to full coverage while maintaining backward compatibility.
## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.1 — compress API endpoint

Added POST /api/v1/compress endpoint to the FastAPI backend. The endpoint accepts a CompressionRequest (text + profile) and returns a CompressionResponse with session_id, compressed_text, recovery_ref, tokens_before, tokens_after, tokens_saved, compression_ratio, and profile. Compression uses the existing CavemanCompressor service with deterministic vocabulary replacement. All 18 existing compression service tests continue to pass.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.1 — MCP Proxy Integration

MC Proxy integration for agent compression with tool retrieval, session management, and HTTP API endpoints. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

MC Proxy integration for agent compression with tool retrieval, session management, and HTTP API endpoints. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

MC Proxy integration for agent compression with tool retrieval, session management, and HTTP API endpoints. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint
