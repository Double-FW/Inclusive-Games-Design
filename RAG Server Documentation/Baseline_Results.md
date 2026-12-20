# Retrieval baseline — Inclusive-Games-Design

Source pin: `64d3207d520ab0124153cf14c31122d10a8cf215`. 7 selected sources, 147 chunks in 1 compressed JSONL shard(s); 2 soft-target oversize chunks retained intact, 7 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five chunk-hit floor: 23/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 82.1% | 82.1% | 82.1% | 0.596 | 71.4% |
| fielded_lexical | 82.1% | 82.1% | 82.1% | 0.659 | 64.3% |
| lexical_fusion | 78.6% | 78.6% | 78.6% | 0.678 | 71.4% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 87.5% | 56.2% | 25.0% | 0.421 | 25.0% |
| fielded_lexical | 75.0% | 50.0% | 25.0% | 0.396 | 0.0% |
| lexical_fusion | 87.5% | 50.0% | 12.5% | 0.556 | 0.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

Observed floors are regression diagnostics, not targets or release criteria. The public challenge set is small. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, actual abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.

Environment: Python 3.12.16 and PyYAML 6.0.3. Existing repository tests run independently; only synthetic fixtures and local preview/export checks, no real publication.
