# 任务001：补全项目并完成全书结构初版

## 目标

在不急于生成长篇正文的前提下，把当前概念变成可连续创作的小说工程。

## 必须完成

### 1. 检查并修订项目上下文

阅读 `AGENTS.md`、`STATUS.md` 和 `project/` 全部文件。

允许：

- 统一矛盾；
- 细化主角和现代家庭；
- 调整暂定历史节点；
- 提出更可靠的叙事顺序；
- 增加必要文件。

不允许：

- 删除中国大陆外部视角；
- 删除东方文化转译主题；
- 删除阶层流动主题；
- 改成现代知识改变历史的爽文；
- 让穿越系统化、游戏化。

### 2. 产出全书详细大纲

创建或重写 `project/10-detailed-outline.md`。

要求：

- 30—36章；
- 六部结构；
- 每章包含：
  - 标题；
  - 时间与地点；
  - 视角；
  - 局势问题；
  - 主要动作；
  - 选择与条件；
  - 物件；
  - 历史/现代因果连接；
  - 认知纠正；
  - 结尾推进；
  - 史料风险；
- 现代章节比例不低于40%；
- 不允许连续超过3章完全停留在历史；
- 最终长安回环必须由前文线索必然导向，不得突然出现；
- 抄本流转链要在大纲层面成立。

### 3. 建立前六章章节卡

按 `templates/chapter-brief.md` 创建：

- `chapter-briefs/chapter-01-*.md`
- 至
- `chapter-briefs/chapter-06-*.md`

### 4. 建立第一批来源卡

至少创建：

- `source-ledger/kumarajiva-translation-workshop.md`
- `source-ledger/japanese-kanbun-and-sutra-reading.md`
- `source-ledger/edo-education-and-literacy.md`
- `source-ledger/fukuzawa-printing-and-western-learning.md`
- `source-ledger/postwar-mobility-and-corporate-life.md`
- `source-ledger/contemporary-education-and-mobility.md`
- `source-ledger/modern-estate-and-book-disposal.md`

无法核实时，清楚写“待核实”，不要编造出处。

### 5. 写叙事声音试片

创建 `drafts/opening-fragment.md`，不超过1500汉字。

必须包含：

- 旧宅或古籍整理现场；
- 一个具体缺字；
- 沈砚第一次显露“我看得懂”的自信；
- 美咲用现实处置问题打断文化判断；
- 第一次穿越前的感官异常。

它是声音测试，不是正式第一章。

### 6. 更新项目记录

更新：

- `STATUS.md`
- `project/08-continuity-ledger.md`
- `review-memos/YYYY-MM-DD-structure-bootstrap.md`

## 验收标准

- 结构不是历史时期顺序排列的文化观光。
- 每个历史段都由现代冲突触发，并改变现代选择。
- 阶层主题有具体机制，而非作者判断。
- 沈砚至少有三次明显犯错或误读。
- 美咲拥有独立于主角的目标和弧线。
- 凛不是象征性儿童。
- 鸠摩罗什和福泽谕吉没有被写成讲师。
- 史料风险已进入来源卡。
- `bash scripts/check-project.sh` 通过。
