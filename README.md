# 《渡海之书》正式创作仓库

这是《渡海之书》的长期创作仓库，用于保存小说设定、结构大纲、章节卡、来源账本、审稿记录和正文草稿。

- 正式书名：**《渡海之书》**
- 类型：历史穿越 / 文化悬疑 / 社会小说 / 轻度魔幻现实主义
- 语言：简体中文
- 核心视角：一个在日本本土之外成长的中国大陆人，如何理解日本文化，以及这种理解如何不断被历史纠正。

## 一句话故事

中国大陆古籍数字化编辑沈砚受托整理日本高桥家的旧藏，在一部平安末至镰仓初期形成的日本《妙法莲华经》卷第二《方便品》训点抄本中发现不同时代留下的刮痕、训点、补纸与批注；每当他过度确定地解释一处文字，便会沿着抄本的物理痕迹和文本谱系，附着于一次改写、传抄或解释发生现场中的普通人。与此同时，高桥家正因相续税申报、旧宅交割、美咲的有期契约工作和凛的私立中学受验发生冲突。历史没有给沈砚答案，只让他看见每一代人如何把自己走出的门变成下一代必须购买的门票。

## 当前版本

- 正式版本：`0.3.4-current-chapter-restructure-pass-1`
- 正式状态：根目录36章是唯一主版本，见 `drafts/chapter-01-*` 至 `drafts/chapter-36-*`
- 正文规模：约7.2万汉字；当前仍是修订稿，不是出版稿
- 当前阶段：主版本重点章节重构第一轮完成，继续进行结构审读与史料复核
- 主版本重构总案：`project/25-current-chapter-restructure.md`
- 主版本执行记录：`review-memos/2026-08-16-current-chapters-restructure-pass-1.md`
- 全书结构：六部36章，见 `project/10-detailed-outline.md`
- 核心设定锁定：见 `project/11-core-setting-lock.md`

### 平行世界实验分支

当前分支 `experiment/parallel-world` 另设一套不覆盖正式稿的结构试验：

- 结构：四部36章，现代时间顺行、历史证据从2000年代逆流至长安；
- 总案：`project/26-parallel-world-reverse-provenance-structure.md`；
- 实验章节卡：`experiments/parallel-world/chapter-briefs/`；
- 实验正文：`experiments/parallel-world/drafts/`；
- 实验连续性：`experiments/parallel-world/continuity-ledger.md`；
- 现代决定链研究：`experiments/parallel-world/source-ledger/modern-decision-chain.md`。

实验版已完成第一轮完整试编及现代线研究重构。根目录正式章节卡、正文和正式连续性账本不因实验版改变。

## 核心设定锁定

后续写作代理不得擅自更改以下设定：

- 书名：**《渡海之书》**
- 佛经传统：鸠摩罗什译《妙法莲华经》卷第二《方便品》
- 抄本形态：平安末至镰仓初期形成的日本《方便品》训点抄本，属于鸠摩罗什译本日本传抄谱系
- 长安术语：罗什本正文采用“方便”，法护旧译可见“善权/善权方便”；“善巧方便”只作现代原语解释线索，不写入罗什草稿或日本抄本本文
- 黑船素材：第10章以1853年后的浦贺来航图、海防传闻和印刷选择表现信息危机；不写成日本首次接触外部世界或明治维新的单一原因
- 旧宅期限：2026年10月相续税申报期限 + 2026年11月底旧宅出售交割期限
- 高桥美咲：京都私立大学有期契约职员，第四个合同年度
- 高桥凛：京都市内公立小学六年级，准备京都—大阪通学圈内大学附属型私立中高一贯校

## 这个仓库如何使用

开始任何创作任务前，先读：

1. `AGENTS.md`
2. `STATUS.md`
3. `project/00-project-context.md` 至 `project/07-history-boundaries.md`
4. 当前任务涉及的结构文件、连续性账本与相关章节卡

在平行世界实验分支工作时，还应读取 `project/26-parallel-world-reverse-provenance-structure.md` 和 `experiments/parallel-world/continuity-ledger.md`。

推荐不要一口气生成全书。先完成来源核实和章节卡，再写正式章节。

## 推荐的第一条 Codex 指令

直接复制 `CODEX_START_PROMPT.md` 中的提示词，或从 `tasks/` 中选择当前阶段任务。

## 目录

```text
AGENTS.md                         Codex 总入口与工作规则
STATUS.md                         当前阶段、已完成内容、开放问题
CHANGELOG.md                      版本变更记录
VERSION                           当前版本号
CODEX_START_PROMPT.md             可直接粘贴给 Codex 的启动指令
project/                          小说长期上下文、结构、大纲、设定锁定
project/10-detailed-outline.md    六部36章详细大纲
project/11-core-setting-lock.md   核心设定锁定版
project/25-current-chapter-restructure.md
                                  正式版本重构总案
project/26-parallel-world-reverse-provenance-structure.md
                                  平行世界逆流证据结构总案
experiments/parallel-world/       不覆盖正式稿的章节卡、正文、研究与连续性
tasks/                            分阶段任务
templates/                        章节卡、史料卡、审稿记录模板
drafts/                           正文草稿与声音测试
chapter-briefs/                   每章写作前的任务卡
source-ledger/                    史实、争议和艺术加工边界
source-ledger/chinese-discourse-on-japan.md
                                 中文语境中的日本文化想象与外部视角材料
review-memos/                     阶段性审读记录
review-memos/2026-08-16-parallel-world-reverse-provenance-prototype.md
                                  平行世界完整试编记录
review-memos/2026-08-16-parallel-world-modern-research-restructure-pass-2.md
                                  平行世界现代线研究与重构记录
scripts/check_novel.py            项目结构与文本基础检查
scripts/check-project.sh          一键检查
```

## 初版目标

初版不是出版稿。它需要做到：

- 有完整开端、发展、转折和结局；
- 现代线与历史线互相推动，不是六篇历史故事的拼盘；
- 主角每次穿越都失去一个原有确信；
- “文化转译”和“阶层流动”通过人物选择呈现；
- 历史事实有来源账本，虚构细节有明确边界；
- 正文不写学术脚注，不把小说写成文化讲座。
- 高潮不依赖人为扩大的灾难；通过手续、延期、费用、资格和责任记录呈现制度性代价。

## 提交前检查

```bash
git diff --check
bash scripts/check-project.sh
```
