#!/usr/bin/env python3
"""
Skill Leader-1: 周报生成脚本
分析 usage-log.jsonl，生成优化报告
"""

import json
import os
from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter

SKILL_LEADER_DIR = Path.home() / ".newmax" / "skills" / "skill-leader-1"
USAGE_LOG = SKILL_LEADER_DIR / "references" / "usage-log.jsonl"
REPORT_FILE = SKILL_LEADER_DIR / "references" / "optimization-report.md"

def load_usage_log():
    """加载使用记录"""
    if not USAGE_LOG.exists():
        return []

    records = []
    with open(USAGE_LOG, 'r', encoding='utf-8') as f:
        for line in f:
            try:
                records.append(json.loads(line.strip()))
            except:
                continue
    return records

def analyze_usage(records):
    """分析使用数据"""
    if not records:
        return {
            "total_tasks": 0,
            "skill_usage": Counter(),
            "confirmation_rate": 0,
            "avg_skills_per_task": 0,
            "top_skills": [],
            "low_usage_skills": [],
            "skip_rate": 0,
        }

    skill_counter = Counter()
    confirmed = 0
    total_matched = 0

    for r in records:
        if 'matched' in r:
            matched = r['matched']
            total_matched += len(matched) if isinstance(matched, list) else 1
            for s in (matched if isinstance(matched, list) else [matched]):
                skill_counter[s] += 1

        if r.get('user_confirmed', False):
            confirmed += 1

    total = len(records)
    confirmation_rate = confirmed / total if total > 0 else 0
    skip_rate = 1 - confirmation_rate

    top_skills = skill_counter.most_common(10)
    low_usage = [s for s, c in skill_counter.items() if c <= 1]

    return {
        "total_tasks": total,
        "skill_usage": skill_counter,
        "confirmation_rate": confirmation_rate,
        "skip_rate": skip_rate,
        "avg_skills_per_task": total_matched / total if total > 0 else 0,
        "top_skills": top_skills,
        "low_usage_skills": low_usage[:10],
    }

def generate_report(analysis, week_start, week_end):
    """生成 Markdown 报告"""

    top_5 = "\n".join([f"- **{name}**: {count} 次" for name, count in analysis['top_skills'][:5]])
    low_usage_str = "\n".join([f"- {s}" for s in analysis['low_usage_skills']]) or "_无_"

    report = f"""# Skill Leader-1 优化报告

**生成时间**：{datetime.now().strftime('%Y-%m-%d %H:%M')}
**统计周期**：{week_start} ~ {week_end}

---

## 概览

| 指标 | 数值 |
|------|------|
| 总任务数 | {analysis['total_tasks']} |
| 平均每次任务匹配技能数 | {analysis['avg_skills_per_task']:.1f} |
| 用户确认率 | {analysis['confirmation_rate']*100:.1f}% |
| 用户跳过率 | {analysis['skip_rate']*100:.1f}% |

---

## 技能活跃度

### TOP 5 最常用技能

{top_5}

### 低使用率技能（使用 ≤1 次）

{low_usage_str}

---

## 匹配质量分析

### 确认率
用户确认推荐技能的比例：{analysis['confirmation_rate']*100:.1f}%

- **高确认率（>80%）**：推荐算法较准确
- **低确认率（<60%）**：需要优化匹配逻辑或补充更多触发词

### 跳过原因推测
- 推荐技能与任务不匹配
- 触发词不够精确
- 用户知道更合适的技能

---

## 优化建议

### 1. 低使用技能处理
对于使用率极低的技能，考虑：
- 补充更精准的触发词
- 合并功能相似的技能
- 更新描述使其更清晰

### 2. 匹配算法优化
- 增加互斥检测，避免推荐功能重叠的技能
- 提高精准匹配的权重
- 引入用户反馈调整权重

### 3. 新增技能检测
定期扫描新安装的技能，自动补充到索引库

---

## 自我反思

### 本周表现
- 匹配准确率：{analysis['confirmation_rate']*100:.1f}%
- 典型问题：{"用户倾向于选择更具体的技能而非通用技能" if analysis['skip_rate'] > 0.2 else "表现良好"}

### 改进方向
1. 增加技能间的差异性描述，减少重叠推荐
2. 补充更多长尾触发词，覆盖边缘场景
3. 考虑引入用户反馈学习

---

**下次报告生成时间**：{(datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')}

---
*由 Skill Leader-1 自动生成*
"""

    return report

def main():
    print("📊 Skill Leader-1 周报生成开始...")

    records = load_usage_log()

    now = datetime.now()
    week_end = now.strftime('%Y-%m-%d')
    week_start = (now - timedelta(days=7)).strftime('%Y-%m-%d')

    analysis = analyze_usage(records)
    report = generate_report(analysis, week_start, week_end)

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"✅ 周报生成完成！")
    print(f"   - 分析了 {analysis['total_tasks']} 条使用记录")
    print(f"   - 确认率：{analysis['confirmation_rate']*100:.1f}%")
    print(f"   - 已保存到 {REPORT_FILE}")

if __name__ == "__main__":
    main()
