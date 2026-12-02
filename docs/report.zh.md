# 对 Mistral，允许少选段落比穷举三段组合带来的增益更大

Wenzhang Du · v1.1.0 · 2026-12-01

[下载报告 PDF](report.zh.pdf)

选段系统可以改变段数、段落成员或阅读顺序，答案总分把三者合在了一起。在 539 道题的同一组六段候选上，Mistral 固定选三段，改为穷举搜索后词元 F1 提高 1.11 分。允许少选后又提高 4.79 分（95% 区间 3.12 至 6.53）。Qwen 和 Gemma 在放宽段数后的增益方向仍不确定。另一组 30 题的实验发现，对 Gemma 而言，同一次换段可以因顺序不同而由收益变为损失。

## 最终答案相同，可能掩盖中途的两次变化

《Lost in the Middle》检验相关信息移到上下文中不同位置后，模型表现怎样变化。选段器还可能随顺序变化而改选成员。要分开两种作用，需要在固定成员倒序后先记录一次答案，允许在新顺序下重新选段后再记录一次。

有道题问，后来加入 Devilment 的主唱创办了哪支乐队。Qwen 最初回答 Cradle of Filth。只给同样两段换序，答案变成 Falling in Reverse。允许在反向顺序下重新选段，又回到 Cradle of Filth。若只看首尾，就会同时漏掉中途答错和随后纠正。

![Devilment 问题在证据反序和重选前后的三次归档回答。](../figures/design.png)

同样两段倒序后，Qwen 从 Cradle of Filth 改答 Falling in Reverse，重新选段后又回到 Cradle of Filth。中间的回答揭示了只比首尾会漏掉的顺序效应。

[来源](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/figures/design.pdf)

## 两条比较路径怎样分开段数、搜索与阅读顺序

给每题固定六个候选段落，用参考答案似然给上下文打分。贪心算法逐段添加，选满三段。固定三段的穷举算法比较全部 20 个三段组合。再把约束放宽为至多三段，空上下文、单段和双段也可入选。第一步在相同段数下换搜索方法，第二步才改变允许的段数。最终用模型实际生成的回答计算准确性。

539 道题来自 HotpotQA、2WikiMultiHopQA 和 MuSiQue。每题各有两种候选池，先在题内平均，再估计区间。嵌套的 89 题子集为 Qwen 和 Gemma 保留了固定顺序下全部 64 个子集的答案。顺序实验使用 30 道配对题，至多三段的 42 个子集都保留正序和倒序的生成结果。

## 最大的实测增益出现在 Mistral 放宽段数时

对 Mistral，从贪心改为固定三段的穷举，答案词元 F1 增加 1.11 分。随后允许较短的上下文，又增加 4.79 分（配对 95% 区间 3.12 至 6.53）。从未舍入的测量计算，总增益为 5.91 分。大部分收益出现在放宽上下文的段落数量后。

![六个词元 F1 配对差值分别显示放宽段数与固定段数搜索的效果。](../figures/paired-comparison.png)

每行在同样 539 道题上配对比较生成答案。放宽预算允许选择少于三段，固定段数搜索则保持恰好三段，把贪心换成穷举。横线为归档的逐项 95% 区间。

[来源](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/reference/budget_search_539.csv)

Qwen 更换搜索方法与放宽段数的差值依次为 −0.35 和 −1.46 分，Gemma 为 +0.65 和 +0.95 分。两者放宽段数的区间都包含零。539 题的实验支持的是与生成器有关的段数效应。

539 道题的配对词元 F1 差值，单位为分。搜索项改变三段组合的选法，预算项允许选择更短的组合。每道题先取两个候选池的均值。见原稿表 2。

| 生成器 | 预算 | 搜索 | 总变化 |
| --- | --- | --- | --- |
| Qwen | −1.46 | −0.35 | −1.81 |
| Gemma | +0.95 | +0.65 | +1.60 |
| Mistral | +4.79 | +1.11 | +5.91 |

[来源](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/data/analysis/A_bootstrap_summary.csv)

## 改变阅读顺序，同一次换段的效果反向

在正反顺序均有答案的 30 道题上，先把 Gemma 原选的三段倒序，成员不动，F1 下降 20.56 分。固定倒序重新选三段，收回 16.54 分。让完全相同的新旧两组成员都按原顺序出现，此次换段反而损失 23.35 分。在这组题上，成员与呈现顺序存在交互。

换用看不到参考答案的交叉编码器评分，89 个检索候选池中有 75 个被贪心和穷举选出完全相同的三段，生成器的回答变化仍有差异。顺序实验覆盖六段候选、短答案和一次整体倒序，其他排列或更长文档还需单独测试。

## 适用范围与答案路径的复核

主要选段实验使用已知参考答案，识别的是离线条件下的变化。在线使用还需在作答前可用的评分信号。CPU 回放把所选段落与 9,702 条回答记录对应，复算配对比较。逐题记录中的段落标识和哈希可回查原始基准。

~~~sh
python -B verify_manifest.py
python -B reproduce.py --out replay
python -B check_methods.py
~~~

## 引用与材料

- [原版论文 · PDF](https://dqswordman.github.io/assets/reports/rag-evidence-selection-paths/manuscript.pdf)
- [固定版本与校验值](https://github.com/dqswordman/rag-evidence-selection-paths/releases/tag/v1.0.1)
- [结果映射与复现范围](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/docs/reproduction.md)
- [交互式证据浏览](https://huggingface.co/spaces/DQSWORDMAN/rag-evidence-selection-paths)
- [方法源码与核验说明](https://github.com/dqswordman/rag-evidence-selection-paths/blob/v1.0.1/docs/methods.md)
- [Lost in the Middle，上下文位置与回答质量](https://aclanthology.org/2024.tacl-1.9/)
