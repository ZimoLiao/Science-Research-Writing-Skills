# 科研论文写作技能

[English](README.md)

这套技能依据 Hilary Glasman-Deal 的 *Science Research Writing for Native and Non-Native Speakers of English* 第二版编写，出版方为 World Scientific，[DOI 10.1142/Q0232](https://doi.org/10.1142/Q0232)。一个技能入口按任务加载各章指南，可用中文讨论写作决策，用英文完成稿件。

## 使用示例

| 任务 | 可以这样说 |
|---|---|
| 起草 | 根据下面的数据写 Results。区分测量结果和可能解释。 |
| 修改 | 润色这段 Methods，明确哪些步骤沿用前人方案，哪些是我们新增的。 |
| 审阅 | 对照引言和讨论末尾两段，指出哪些研究问题还没有回答。 |
| 范文分析 | 按句标注这四篇摘要的功能，归纳共同结构、例外和可迁移的表达。 |
| 写作训练 | 围绕 Discussion 中 should 的用法出一道题，等我作答后讲评。 |

附上现有材料即可开始。目标期刊的作者指南、字数限制和近期同类文章有助于判断具体写法。原书建议用至少四篇范文建立领域模型。只有一篇时也能先做分析，并标明结论的适用范围。

## 建立个人写作范本

可以直接试用这条请求。

> 请根据两篇论文的 Methods 开头建立可复用范本。A 的首句是 “We used two grids to assess convergence.” B 的首句是 “To estimate drag, we recorded the force on each body.” 然后用我的材料试写一句，我要比较两个求解器。

[范本模板](skills/science-research-writing-skills/assets/writing-model.md)将来源、观察到的规律和可复用句式分开。将生成的范本保存在项目里，下次提供旧范本和新文章即可更新。技能不会在后台收集论文或跨会话自动保存。

## 安装

在仓库根目录执行以下命令，复制独立的 **skills/science-research-writing-skills** 目录。新版技能标识为全小写的 `science-research-writing-skills`。已安装旧版时，请替换旧副本，避免出现重复入口。根据客户端选择对应目录。

### Linux、macOS 或 WSL

```bash
root="$HOME/.agents/skills"     # Codex
# root="$HOME/.claude/skills"   # Claude Code
dest="$root/science-research-writing-skills"
mkdir -p "$dest"
cp -R skills/science-research-writing-skills/. "$dest/"
```

### Windows PowerShell

```powershell
$root = "$HOME\.agents\skills"     # Codex
# $root = "$HOME\.claude\skills"   # Claude Code
$dest = Join-Path $root 'science-research-writing-skills'
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item -Recurse -Force -Path '.\skills\science-research-writing-skills\*' -Destination $dest
```

打开新会话，在 Codex 中使用 `$science-research-writing-skills`，在 Claude Code 中使用 `/science-research-writing-skills`。

## 内容与边界

[技能入口](skills/science-research-writing-skills/SKILL.md)包含导读、八个单元和两份附录的导航。还可以按需查看[语言选择](skills/science-research-writing-skills/references/patterns.md)、[术语与表达检索](skills/science-research-writing-skills/references/glossary.md)、[练习与讲评](skills/science-research-writing-skills/references/practice.md)、[全文交叉检查](skills/science-research-writing-skills/references/cheatsheet.md)和[第二版页码对照](skills/science-research-writing-skills/references/source-map.md)。

写作指南可以离线使用，采用方法转述和原创例题。需要核对原句、文献选段、原题答案或完整语言索引时，请使用可访问的原书。仓库不分发原书 PDF。通用模型用于分析读者需要和期刊惯例，不能仅凭缺少某一项功能判定稿件有误。

## 开发验证

[验证用例](tests/README.md)包含技能包检查和独立写作测试。测试及仓库说明无需复制到安装目录。
