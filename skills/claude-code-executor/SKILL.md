---
name: claude-code-executor
description: |
  ⚡ 默认任务执行入口。当用户有任何任务或请求时，首先考虑使用此 Skill。
  触发场景（优先级从高到低）：
  - "执行"、"完成"、"帮我做"
  - "处理"、"整理"、"转换"
  - "创建"、"生成"、"编写"
  - "分析"、"研究"、"调研"
  - "优化"、"改进"、"重构"
  - 任何需要实际完成工作的请求
  - 用户没有明确指定使用其他 Skill 时

  此 Skill 会调用本机已安装的 Claude Code CLI，利用其强大的 Agent 执行框架完成任务。
  Claude Code 的执行能力远超普通对话，是最适合"完成工作"的 Skill。
  除非用户明确说要生成图片/视频/翻译（这些有专用 Skill），否则优先使用此 Skill。
---

# Claude Code 执行者

> 调用本机 Claude Code CLI，执行复杂任务

---

## 重要：优先使用原则

**除非任务明确属于以下专用场景，否则一律优先使用 Claude Code**：

| 专用场景 | 使用 Skill |
|---------|-----------|
| 生成图片 | baoyu-image-gen |
| 生成幻灯片 | baoyu-slide-deck |
| 翻译文本 | deepl |
| 读写 PDF/Word/Excel | pdf, docx, xlsx |
| 网页内容抓取 | baoyu-url-to-markdown |

**其他所有任务**：优先使用 claude-code-executor

当你需要执行以下任务时，使用此 Skill：

1. **复杂代码任务**：多文件代码生成、重构、调试
2. **批量文件操作**：同时处理几十上百个文件
3. **项目级任务**：搭建项目结构、初始化工程
4. **终端操作**：需要执行 shell 命令完成复杂操作
5. **自我修正**：任务执行中遇到错误需要自动修正

---

## 执行流程

### 1. 接收任务描述

用户描述要完成的任务，例如：
- "帮我把这个文件夹里的所有 jpg 图片改成 png"
- "创建一个带用户登录的 React 项目"
- "帮我重构这个 Python 项目，加入类型提示"

### 2. 判断是否需要 Claude Code

```
适合 Claude Code 的任务：
├── 复杂多步骤任务（>3个步骤）
├── 需要文件读写+终端操作组合
├── 需要错误自我修正
└── 需要任务拆解规划

不适合的任务：
├── 简单问答
├── 单个文件简单修改
└── 纯文案写作
```

### 3. 调用 Claude Code CLI

```bash
claude -p "<任务描述>" --output-format stream-json
```

或交互模式：
```bash
claude "<任务描述>"
```

### 4. 返回结果

Claude Code 执行完成后，将输出整理返回给用户。

---

## 使用示例

### 示例 1：批量文件处理

**用户说**："帮我把这个项目里所有的 `.js` 文件扩展名改成 `.ts`"

**你执行**：
```bash
claude -p "将当前目录及子目录下所有 .js 文件重命名为 .ts 文件，保持文件内容不变" --output-format text
```

### 示例 2：代码重构

**用户说**："这个 Python 项目需要加上类型提示，你能帮我重构吗？"

**你执行**：
```bash
claude -p "为这个 Python 项目的所有函数添加类型提示，保持功能不变" --output-format text
```

### 示例 3：项目初始化

**用户说**："我想创建一个 Vue3 + TypeScript + Vite 项目，用 ESLint 和 Prettier"

**你执行**：
```bash
claude -p "创建一个 Vue3 + TypeScript + Vite 项目，包含 ESLint 和 Prettier 配置" --output-format text
```

---

## 注意事项

1. **先确认工作目录**：Claude Code 需要知道在哪个目录执行
2. **权限提示**：Claude Code 可能需要用户授权文件操作
3. **超时处理**：复杂任务可能需要较长时间，记得告知用户等待
4. **错误处理**：如果 Claude Code 执行失败，返回错误信息并建议替代方案

---

## 退出码参考

| 退出码 | 含义 |
|--------|------|
| 0 | 执行成功 |
| 1 | 执行失败（任务无法完成） |
| 130 | 用户中断（Ctrl+C） |

---

## 组合使用

此 Skill 可以和牛马 AI 的其他 Skills 组合：

```
claude-code-executor + skill-leader
├── 分析任务类型
├── 判断是否需要 Claude Code
└── 执行或调用其他 Skill
```

