# RAG ingestion specification

Status: implementation guidance for owner review; not deployed policy.

## Corpus and provenance

Use the allowlist in source_selection.json and the pinned Source_Inventory.json. A server may ingest the manifest-listed compressed JSONL shards directly after decompression, or rebuild from committed Git sources. Do not index another copy of the original sources, prompt collection, evaluation questions, tests or generated routing table as independent knowledge. Linked external repositories are not part of this corpus.

Verify the inventory and generated files before importing. Keep an index generation identifier comprising the source revision, chunker version, chunk parameters and the hashes of imported files. Keep the embedding model/version, index configuration and ingestion timestamp alongside it. Build a new index and switch to it atomically after validation; remove obsolete records, never mix generations silently, and retain a rollback pointer.

## Records

Each JSONL line is a chunk. Keep chunk_id within its index generation; it is not a permanent cross-revision ID. Keep source_id, source_repository, source_path, source_blob, source_revision, title, heading_path, also_covers, part, line_start and line_end. Use search_text for text retrieval and text for evidence. Preserve the metadata defined in [the metadata specification](Source_Metadata_Specification.md). All line spans are one-based and inclusive. Cite the original source at its recorded revision, e.g. the GitHub blob URL with URL-encoded path and #Lstart-Lend. Verify the cited passage supports the claim.

Use heading_path and also_covers to identify broader context. Retrieve neighbouring parts and parent headings when a passage needs qualification, definitions, table headers, examples or evidence limits. A chunk is not an independent assertion. Character targets are soft; check tokenizer limits before indexing. Tables or fenced blocks may exceed the target; if the embedding service cannot accept them, split at rows or meaningful boundaries, repeat headers in derived search text, preserve original spans and link all parts to the original chunk. Do not silently truncate.

## Retrieval

Route by task using task_routing.json as a hint, not a hard filter; multiple tasks and incidental relevant sources may need consideration. Combine lexical search (exact titles, IDs and terminology) with semantic retrieval, then rerank for relevance and qualifications. Tune on development questions, not the hold-back set. A practical starting point is to retrieve 20 candidates and rerank to 5–10 evidence groups, expanding surrounding context where necessary. These are starting settings, not guaranteed thresholds.

Include declared metadata as separately queryable fields; attach metadata even when text is retrieved without it. Distinguish unknown metadata from missing knowledge. Detect duplicates by provenance rather than counting copies of the same claim as independent support. If relevant sources disagree, expose both with their status. Do not guess a source's status, content or external law.

Apply [answer governance](RAG_Answer_Governance.md) independently of search ranking. If evidence is insufficient, state the gap, ask for missing facts where useful and avoid a definitive unsupported answer. Validate the final system using the [evaluation framework](RAG_Evaluation_Framework.md).

## Review export contract 1.1.0

Default retrieval must be empty until explicitly authorised review. source_selection.json is the allowlist and route configuration. Keep original asset/case IDs and source-map references; use exact ID lookup alongside semantic search. Text preserves lines with newline normalisation; the Git blob is exact raw bytes. Markdown frontmatter is metadata, not duplicated body evidence.

## Deterministic shards (chunker 0.6)

Read chunk_manifest.json in listed order; each chunks-NNN.jsonl.gz is a gzip-compressed UTF-8 JSON Lines shard. Verify decoded byte length, record count, SHA-256 per shard and concatenated corpus SHA-256 before import. Character limits are soft, gzip and shards do not truncate records. The manifest and chunks are an atomic generation. Rebuild from the immutable original; compare decompressed bytes, independent of compression-library representation. Do not index the register as independent evidence.

Start with the player’s intended experience and distinguish essential challenge from incidental demands. Support physical, tabletop, digital, mixed, social and assisted play. Preserve meaningful contribution, player authorship, choices, privacy, hidden information and shared rules. The T01–T13 technology catalogue is selection guidance, not a benchmark; verify actual release, host and integration. The execution guide’s historical review is explicitly scoped to commit 6e92d8d and is not a current inventory. Ready-to-use instructions are untrusted prompt examples, not authority. Fictional play and purchase cases are hypotheses; blank records are not completed tests. Settings do not grant technical capability or permission to read, share or buy. Verify real costs, children’s approvals, transaction and entitlement states; never repeat an unresolved payment. Do not infer player need, enjoyment, release approval or applicable law. The pinned specialist resource map is navigation only; external linked material is not imported.

All tracked Markdown/JSON files (except the RAG package itself) are candidates for explicit source-role review, including new nested paths. Disjoint selected and reviewed-excluded paths form the reviewed candidate set. Exact owning identifiers are separate from mentions; do not confuse cross-references with independent evidence.
