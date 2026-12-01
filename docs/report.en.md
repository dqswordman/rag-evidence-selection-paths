# Separating passage count, combination search and passage order

From Evidence Scores to RAG Answers: Budget, Search, and Presentation

Wenzhang Du · Open Research Reports · v1.0.3 · 2026-12-01

With six candidate passages per question, exhaustive search at exactly three passages and permission to use fewer passages are separate interventions. On 539 questions, Mistral gained 1.11 token-F1 points from changing search at fixed size and 4.79 from allowing shorter contexts. A second panel reverses the same passages before the selector can choose again.

## Three archived answers to the Devilment question

Which band did the musician who would later sing for Devilment found? Qwen answers “Cradle of Filth” with the two selected passages in their original order. Swapping those passages changes the answer to “Falling in Reverse.” If the selector can choose passages again under the new order, Qwen returns to “Cradle of Filth.” A comparison of the first and last answers would record no change.

![Three saved answers to the Devilment question across changes in order and membership.](../figures/design.png)

Figure 1. Read the saved Qwen answers from left to right. The first change reverses the same two passages. The second allows the selector to replace a passage under the reversed order.

[Source data](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/figures/design.pdf)

## Two comparisons on the same six candidates

Start with six candidate passages. A greedy selector picks three, one at a time. An exhaustive selector scores every three-passage combination. Comparing the two measures what better search buys at the same size. The next step allows the exhaustive selector to choose zero, one or two passages as well. All selections use the reference answer’s likelihood. Token F1 measures the answer the generator actually produced.

The 539-question panel spans HotpotQA, 2WikiMultiHopQA and MuSiQue, with two pool constructions for each question. The analysis averages the two tracks within question before estimating uncertainty. A nested panel of 89 questions has all 64 canonical subset answers for Qwen and Gemma. On 30 matched questions, each of the 42 sets of size at most three has an answer in both orders.

## Fixed-size search and a flexible passage budget

Keep the passage count at three to compare greedy with exhaustive search. Then let exhaustive search choose a shorter set from the same six candidates. For Mistral the second change contributes 4.79 points (paired 95% interval 3.12 to 6.53), compared with 1.11 for the first. The total computed before rounding is 5.91. The shorter-context intervals for Qwen and Gemma include zero.

![Six paired token-F1 effects divide selection changes into passage budget and fixed-size search.](../figures/paired-comparison.png)

Each row pairs generated answers on the same 539 questions. Budget release allows fewer than three passages. Same-size search replaces greedy with exhaustive selection at exactly three. Horizontal lines show the recorded pointwise 95% intervals.

[Source data](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/reference/budget_search_539.csv)

Paired changes in token F1 (points) on 539 questions. “Search” changes how a trio is chosen and “Budget” allows shorter sets. Each question contributes the mean of its two pools. Manuscript Table 2.

| Generator | Budget | Search | Total |
| --- | --- | --- | --- |
| Qwen | −1.46 | −0.35 | −1.81 |
| Gemma | +0.95 | +0.65 | +1.60 |
| Mistral | +4.79 | +1.11 | +5.91 |

[Source data](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/data/analysis/A_bootstrap_summary.csv)

## Reversal before reselection

On 30 matched questions with exactly three passages, reversing Gemma’s original selection costs 20.56 F1 points. With that reversed order fixed, choosing a new set recovers 16.54 points. Compare the very same old and new sets in the original order and the new set loses 23.35 points. The effect attributed to changing membership therefore depends on the order used for the comparison.

An answer-blind cross-encoder offers a check on a different selection objective. On the 89 retrieval-built pools, greedy and exact three-passage search choose identical sets in 75 cases. The observed answer changes still differ by generator. The size of the pool, the short-answer format and the single reversal bound the interpretation.

## Trace each answer to its passages

The CPU replay checks 9,702 records that link a selected set to its generated answer, then recomputes 279 paired statistics. Passage IDs and text hashes identify the inputs in the source benchmarks. Use those benchmarks for the original passage text.

The original selection code independently finds masks 5 and 33 on the two saved utility surfaces for the Figure 1 question. The archived model loader, likelihood scorer and greedy generation routines are provided alongside it.

```sh
python -B verify_manifest.py
python -B reproduce.py --out replay
python -B check_methods.py
```

## Citation and materials

[Original manuscript · PDF](https://dqswordman.github.io/assets/reports/rag-evidence-selection-paths/manuscript.pdf) · [Frozen release and checksums](https://github.com/dqswordman/rag-evidence-selection-paths/releases/tag/v1.0.1) · [Result map and reproduction scope](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/docs/reproduction.md) · [Interactive evidence explorer](https://huggingface.co/spaces/DQSWORDMAN/rag-evidence-selection-paths) · [Method implementation and worked checks](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/docs/methods.md)
