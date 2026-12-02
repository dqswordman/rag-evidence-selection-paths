# For Mistral, allowing fewer passages buys more than searching all triples

Wenzhang Du · v1.1.0 · 2026-12-01

[Download the report PDF](report.en.pdf)

A selector can improve a RAG answer by changing the number of passages, their membership or their order. With the same six candidates on 539 questions, Mistral gained 1.11 token-F1 points from exhaustive search at fixed size and a further 4.79 points from allowing shorter contexts (95% interval 3.12 to 6.53). Qwen and Gemma did not show a clear shorter-context gain. In a separate 30-question experiment, the same change of passages could help or hurt Gemma depending on their order.

## An unchanged final answer hides two changes along the way

Lost in the Middle tested what happens when relevant information moves within the context. Here the selector itself can change what is read after the order changes. To separate the two decisions, record the answer after reversing a fixed set and again after choosing a new set in that order.

One question asks which band the future Devilment vocalist founded. Qwen first answers Cradle of Filth. Reversing the same two passages changes the answer to Falling in Reverse. Reselecting under the reversed order restores Cradle of Filth. The endpoint alone would hide the loss and the recovery.

![Three saved answers to the Devilment question across changes in order and membership.](../figures/design.png)

Qwen answers Cradle of Filth, then Falling in Reverse after the same two passages switch places, then Cradle of Filth after reselection. The intermediate answer reveals the order effect that the two endpoints conceal.

[Source](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/figures/design.pdf)

## Two paths isolate the decisions a selector can change

Start with the same six candidate passages and score contexts by reference-answer likelihood. Greedy selection adds passages one at a time until it has three. Exhaustive search at size three compares all 20 triples. Allowing that search to consider up to three passages adds the empty context, singletons and pairs. The first contrast changes search at equal size, and the second changes the feasible set of sizes. Outcomes use the actual generated answers.

Across HotpotQA, 2WikiMultiHopQA and MuSiQue, each of the 539 questions has two candidate pools. Their effects are averaged within question before uncertainty is estimated. A nested panel has all 64 canonical subset answers on 89 questions for Qwen and Gemma. The order experiment has 30 matched questions with every one of the 42 sets of size at most three decoded in both orders.

## The largest measured gain is specific to Mistral and passage count

On Mistral, changing greedy selection to exhaustive search at exactly three adds 1.11 token-F1 points. Allowing shorter sets then adds 4.79 (paired 95% interval 3.12 to 6.53). The total computed from unrounded measurements is 5.91. Most of the measured gain came from allowing the selector to send fewer passages to Mistral.

![Six paired token-F1 effects divide selection changes into passage budget and fixed-size search.](../figures/paired-comparison.png)

Each row pairs generated answers on the same 539 questions. Budget release allows fewer than three passages. Same-size search replaces greedy with exhaustive selection at exactly three. Horizontal lines show the recorded pointwise 95% intervals.

[Source](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/reference/budget_search_539.csv)

For Qwen, the fixed-size and budget changes are −0.35 and −1.46 points. For Gemma they are +0.65 and +0.95. Both budget intervals include zero. The 539-question comparison therefore supports a model-specific budget effect.

Paired changes in token F1 (points) on 539 questions. “Search” changes how a trio is chosen and “Budget” allows shorter sets. Each question contributes the mean of its two pools. Manuscript Table 2.

| Generator | Budget | Search | Total |
| --- | --- | --- | --- |
| Qwen | −1.46 | −0.35 | −1.81 |
| Gemma | +0.95 | +0.65 | +1.60 |
| Mistral | +4.79 | +1.11 | +5.91 |

[Source](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/data/analysis/A_bootstrap_summary.csv)

## The same membership change reverses sign when the order changes

On the 30 questions with order-matched answers, reverse Gemma’s original three passages while keeping their membership fixed. F1 falls 20.56 points. Keeping the reversed order and reselecting the trio recovers 16.54 points. Evaluate those same old and new trios in their original order and reselection instead costs 23.35 points. Membership and presentation interact in this panel.

A cross-encoder that cannot see the reference gives a second selection criterion. Greedy and exhaustive triples agree in 75 of 89 retrieval-built pools, but generators still respond differently. The ordering comparison studies one reversal, six-candidate pools and short answers. It does not establish a general best ordering for longer contexts.

## Scope and replay of the answer paths

The main passage decisions use a known reference and identify offline changes. A production selector would need an answer-blind scoring rule. The CPU replay joins selected passages to 9,702 recorded answers and recovers the paired comparisons. Each question retains passage IDs and hashes so that the path can be traced back to the source benchmarks.

~~~sh
python -B verify_manifest.py
python -B reproduce.py --out replay
python -B check_methods.py
~~~

## References and materials

- [Original manuscript · PDF](https://dqswordman.github.io/assets/reports/rag-evidence-selection-paths/manuscript.pdf)
- [Frozen release and checksums](https://github.com/dqswordman/rag-evidence-selection-paths/releases/tag/v1.0.1)
- [Result map and reproduction scope](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/docs/reproduction.md)
- [Interactive evidence explorer](https://huggingface.co/spaces/DQSWORDMAN/rag-evidence-selection-paths)
- [Method implementation and worked checks](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/docs/methods.md)
- [Lost in the Middle, context position and answer quality](https://aclanthology.org/2024.tacl-1.9/)
