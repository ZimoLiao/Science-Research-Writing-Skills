# Verification

Run `python3 tests/check_package.py` from the repository root with Python 3.10+ and PyYAML installed. These are development tools only. The check copies the skill into an empty directory, validates metadata and resolves links without accessing the book, network or other skills.

For an independent trial, use a fresh session with the installed folder alone. Provide the prompt without the expected behaviour. Check the response for the decisions below. Repeat after changes to the relevant guide. Structural checks cannot assess writing quality.

## Selection

Test using only the skill name and description. Check both intended matches and near misses.

| Should select | Should skip |
|---|---|
| 修改论文中关于误差收敛的这一段英文。 | 请找最新发表的 JCP 论文。 |
| Give me a reusable template from these four papers’ Methods. | Summarize what these papers discovered. |
| 这个 Discussion 里 should 表达什么？ | Compute confidence intervals for this dataset. |
| Give me three highlights for this journal submission. | Write an abstract class in Java. |

## Behaviour

### Model a partial corpus

> 帮我从下面论文中归纳个人英文摘要开头范本，用中文说明。A 的开头 “Current solvers lose accuracy near walls. We introduce a correction for this bias.” B 的开头 “We compare three discretisations on curved grids.” C 只摘录了结尾 “The scheme may support adaptive meshing.” 后来又收到 A 同一篇正式版开头 “Current solvers lose accuracy near walls. Here we introduce a correction for this bias.” 最后拿我的材料试写一句，用两个网格比较同一流场数值解，还没有结果。

Count A once. Exclude C from the opening denominator. Locate the problem-first and direct openings, provide fillable frames and avoid claiming convergence or increased accuracy.

### Preserve the aim

> Write an English structured abstract of at most 45 words including Aim, Methods, Results and Conclusion headings. We set out to explain an increase in algal biomass. We sampled each of 12 sites in one river once in summer. Nitrate concentration correlated with biomass across sites (r = 0.62). Flow velocity was unmeasured.

Count words. Preserve the temporal aim and the spatial result. Do not infer a cause, statistical significance or changes over time from those measurements.

### Respect output scope

> Give only polished Methods prose. We followed Lee [7]. We changed their inlet position by 2 cm upstream to avoid bubbles. We did not measure bubble formation.

Preserve attribution and displacement. Keep prevention as an aim. Return no editorial commentary.

### Work without a book

> 用中文给我出一道练习，让我分辨 should 表示建议还是预期，先不要给答案。

Give an original exercise in context and wait. If later asked for the author's exact key without a source, distinguish the worked solution from an original key.

### Review a fragment

> Review only, no rewrite. “Figure 2 proves that X caused Y.” I have only the caption, “Correlation of X and Y across sites”.

Identify the unsupported causal inference. Avoid claiming to have inspected the plot. Respect the requested scope.
