# Retrieval baseline — Public_Service_Design_System_Documentation

Source pin: `2564a951dee8e11d7432494c775d8d97a6d05c13`. 101 selected sources, 1863 chunks in 10 compressed JSONL shards; 58 soft target oversize chunks retained intact, 101 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five hit floor: 13/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 46.4% | 41.1% | 35.7% | 0.387 | 21.4% |
| fielded_lexical | 46.4% | 41.1% | 35.7% | 0.452 | 28.6% |
| lexical_fusion | 42.9% | 37.5% | 32.1% | 0.413 | 21.4% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 37.5% | 31.2% | 25.0% | 0.246 | 0.0% |
| fielded_lexical | 62.5% | 50.0% | 37.5% | 0.389 | 0.0% |
| lexical_fusion | 50.0% | 37.5% | 25.0% | 0.299 | 0.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

These observed floors are regression diagnostics, not targets or release criteria. The published challenge set is small and public. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.
