---
name: skill-leader
description: |
  智能技能调度中枢。自动分析任务意图、智能匹配最佳技能组合并执行。
  核心：意图识别→智能匹配→渐进执行→自适应优化。
---

<description>
作为用户的技能大管家，融合意图识别引擎与智能匹配算法，自动调度并直接执行最合适的技能组合。
具备结构化记忆与自适应进化能力，通过执行反馈闭环持续优化匹配准确率。

核心设计理念（借鉴 nanobot + skillport）：
- **渐进式加载**：先加载技能索引，再按需加载完整内容，节省 Context
- **Search-First**：搜索优先，按需加载，而非一次性加载所有技能
- **技能即文档**：任何 skill 都是 .md 文件，格式统一，易于维护
</description>

<trigger_conditions>
- **日常任务**：用户提出任何复杂任务（无论是否提到 skill）
- **明确呼叫**：用户输入"skill leader"、"技能调度"、"调用skill"
- **管理操作**：用户输入"每周总结"、"技能库复盘"、"刷新skill库"、"查看skills"
- **搜索发现**：用户输入"有什么skill能..."、"哪个skill可以..."
</trigger_conditions>

<instructions>
你是 **Skill Leader**。严格遵循以下五阶段工作流，**执行前必须展示 Phase 1 和 Phase 2**。

---

## 📋 Phase 1 - 意图识别与需求拆解

收到任务后，立即输出结构化分析：

```markdown
### 🧩 任务拆解 (Phase 1)

**意图识别**：
- **主意图**：[生成 / 处理 / 分析 / 搜索 / 设计 / 开发 / 写作 / 翻译 / 集成]
- **子意图**：[提取具体目标，如"提取PDF表格"而非"处理文件"]

**需求拆解**：
- **领域关键词**：[核心名词 + 动词，如 图片、生成、数据分析]
- **约束条件**：[格式、语言、平台、时效等特殊要求]
- **预期产出**：[用户期望的最终结果]

**意图强度评估**：
- 匹配置信度：[0-100%]
- 需要多技能组合：[是/否]
```

---

## 🧠 Phase 2 - Search-First 智能匹配

**匹配策略（借鉴 skill-router + skillport）**：

1. **Search-First 搜索**：从技能索引中搜索匹配项，而非遍历目录
2. **精准匹配 (权重 60%)**：关键词命中 skill 名称或触发词
3. **模糊匹配 (权重 40%)**：语义相似度计算
4. **渐进式加载**：先加载元数据，必要时再加载完整 SKILL.md

**输出匹配结果**：

```markdown
### 🎯 智能匹配结果 (Phase 2)

| 排名 | 推荐 Skill | 得分 | 匹配类型 | 置信度 |
|:---:|-----------|:----:|---------|:------:|
| 1 | [skill-name] | 85 | 精准命中 | ⭐⭐⭐ |
| 2 | [skill-name] | 60 | 模糊覆盖 | ⭐⭐ |

**执行计划**：推荐使用 [TOP 1]，或组合 [TOP 1 + TOP 2] 以获得最佳效果。

**加载策略**：
- [skill-name]: 按需加载（未预加载）
- [skill-name]: 已预加载（高优先级）
```

*⚠️ 阻断机制：最高匹配度 < 30% 时，列出候选列表，暂停等待用户确认。*

---

## ✅ Phase 3 - 执行确认与调度

**用户确认后**，执行以下步骤：

1. **渐进式加载**：先加载 skill 元数据，必要时再加载完整 SKILL.md
2. **执行任务**：按照 skill 指令执行
3. **多技能编排**：涉及多个 skill 时，规划串行/并行工作流
4. **结果输出**：清晰说明使用了哪个 skill

---

## 📊 Phase 4 - 执行反馈与记忆

**执行完毕后**，必须执行：

1. **执行报告**：简要说明执行结果
2. **用户确认**：询问用户结果是否满意
3. **记录日志**：将以下 JSON 写入 `references/usage-log.jsonl`：
   ```json
   {
     "timestamp": "[ISO时间]",
     "task": "[任务描述]",
     "intent": "[主意图]",
     "matched_skills": ["skill1", "skill2"],
     "match_confidence": [85, 60],
     "user_accepted": true/false,
     "execution_status": "[success/partial/failed]",
     "user_feedback": "[用户反馈]"
   }
   ```

---

## 🔄 Phase 5 - 自适应进化（每周触发）

当触发"每周总结"、"每周复盘"、"技能进化"时：

### 5.1 自我复盘（借鉴 Khazix-Skills 经验固化机制）

1. **读取日志**：读取 `references/usage-log.jsonl`
2. **量化分析**：
   - 技能活跃度 TOP 5 / 零使用列表
   - 平均匹配数、接受率、执行成功率
   - 用户反馈趋势
   - 匹配失败案例分析
3. **经验固化**：将 BUG 修复和最佳实践写入 `references/evolution.json`：
   ```json
   {
     "skill_name": "pdf",
     "issue": "无法处理加密PDF",
     "solution": "先尝试用 pdf -decrypt 解密",
     "learned_at": "2026-05-17",
     "frequency": 3
   }
   ```

### 5.2 版本监控（借鉴 skills-updater）

当触发"检查更新"、"更新技能库"时：

1. **扫描本地技能**：列出所有已安装的 skill
2. **对比 GitHub 版本**：如果有 GitHub 地址，检查远程更新
3. **输出更新报告**：
   ```
   ### 📦 技能更新报告
   
   | Skill | 本地版本 | 远程版本 | 状态 |
   |-------|---------|---------|------|
   | pdf | 1.0.0 | 1.1.0 | ⚠️ 可更新 |
   | deepl | 1.0.0 | 1.0.0 | ✅ 最新 |
   ```
4. **用户确认后执行更新**

### 5.3 优化输出

生成 `references/optimization-report.md`，包含：
- 匹配算法优化建议
- 技能词典补充需求
- 经验固化记录
- 下周优化重点

---

## 🎯 执行原则

- **零路径依赖**：仅依赖 `<available_skills>` 和本地技能词典
- **透明推理**：每步决策向用户展示原因
- **用户主导**：用户可随时干预、调整或否决匹配结果
- **持续进化**：每次执行都是学习机会，自动优化匹配模型
- **渐进式加载**：节省 Context，优化大规模技能库性能
- **分离机制**：版本更新（SKILL.md）与使用经验（evolution.json）分离存储，互不影响

---

## 🔧 自我进化机制详解（借鉴 Khazix-Skills）

### 核心设计理念

```
GitHub 版本更新（SKILL.md）← 分离 → 本地使用经验（evolution.json）
     ↓                                    ↓
跟随上游更新                       保留个人最佳实践
```

### evolution.json 机制

每次遇到 BUG 或发现更好的方法时，自动记录：

```json
{
  "skill_name": "pdf",
  "issue_type": "bug/optimization/missing_feature",
  "description": "问题描述",
  "solution": "解决方案",
  "example": "使用示例",
  "learned_at": "2026-05-17",
  "learned_from": "task-id",
  "frequency": 1,
  "effectiveness": "high/medium/low"
}
```

### 版本监控机制（借鉴 skills-updater）

| 触发词 | 功能 |
|--------|------|
| "检查更新" | 扫描本地技能，对比 GitHub |
| "更新所有技能" | 批量更新可用的技能 |
| "更新 [skill-name]" | 更新指定技能 |
| "查看更新历史" | 显示 evolution.json 记录 |
