# 给 Codex 的启动指令

将下面这段直接粘贴给 Codex：

```text
请把当前仓库视为《渡海之书》的正式创作仓库。

先完整阅读根目录 AGENTS.md、STATUS.md、project/ 下全部上下文文件，以及 tasks/001-bootstrap-and-outline.md。不要立即写长篇正文。

执行 tasks/001-bootstrap-and-outline.md 的全部内容：
1. 检查现有目录和文件是否自洽；
2. 修订并补全项目设定，但不要改变三条核心主题；
3. 产出完整的非线性双螺旋结构、30—36章详细大纲；
4. 为前6章创建 chapter-briefs；
5. 建立第一批 source-ledger 研究卡，明确已核实、待核实和艺术加工；
6. 更新 STATUS.md；
7. 运行 bash scripts/check-project.sh；
8. 创建 review-memos/ 下的阶段审查记录。

本轮不要生成全书，只允许在 drafts/ 写一份不超过1500字的 opening-fragment.md，用来验证叙事声音。所有高风险历史事实必须进入来源卡；无法联网或无法核实时，明确标为待查，不要编造来源。

完成后汇报：创建或修改的文件、结构选择、主要假设、仍需人工决定的问题。
```

## 第二轮指令：写开篇

```text
阅读 AGENTS.md、STATUS.md、project/、tasks/002-draft-opening.md，以及前6章 chapter-briefs。根据已批准的大纲，执行 tasks/002-draft-opening.md。

完成正式第1—3章，每章约2500—4500个汉字。先删掉或吸收 drafts/opening-fragment.md，避免重复。写完后进行连续性检查，更新 STATUS.md、project/08-continuity-ledger.md、相关来源卡和 review memo。运行 bash scripts/check-project.sh。
```

## 第三轮指令：完成初稿

```text
阅读 AGENTS.md、STATUS.md、project/、全部已写正文和 tasks/003-complete-first-draft.md。

按大纲分批完成全书初稿。每一批最多写3章；每批先补齐章节卡，写完后更新连续性账本和 STATUS.md，再继续下一批。不得为了赶进度缩成故事梗概。发现结构问题时先修订大纲并记录原因。

完成全稿后运行 bash scripts/check-project.sh，并生成一份全稿审查 memo，列出结构断点、文化讲义段落、历史待查项、人物弧线缺口和下一轮修订优先级。
```
