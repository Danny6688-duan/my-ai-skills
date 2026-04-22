#!/usr/bin/env python3
"""
Skill Leader-1: 扫描并分析 ~/.newmax/skills/ 下的所有 SKILL.md
生成 skill-registry.json 技能数据库
"""

import json
import os
import re
from pathlib import Path
from datetime import datetime

SKILLS_DIR = Path.home() / ".newmax" / "skills"
OUTPUT_FILE = Path(__file__).parent.parent / "references" / "skill-registry.json"

CATEGORY_RULES = {
    "AI图片生成": ["image-gen", "cover-image", "infographic", "article-illustrator", "xhs-images", "comic", "algorithmic-art", "canvas-design", "brand-guidelines"],
    "文档处理": ["pdf", "docx", "pptx", "xlsx", "feishu-doc-reader"],
    "视频与多媒体": ["remotion-video", "ffmpeg-usage", "slack-gif-creator"],
    "网页与网络": ["web-access", "url-to-markdown", "danger-x-to-markdown", "post-to-x", "post-to-wechat"],
    "前端开发": ["frontend-design", "web-artifacts-builder", "webapp-testing"],
    "数据分析": ["data-analysis", "pm-analytics"],
    "产品管理": ["pm-prd-writer", "pm-competitor-deconstructor", "pm-postmortem-writer"],
    "内容创作": ["blog-post-writer", "slide-deck", "format-markdown", "markdown-to-html"],
    "效率工具": ["deepl", "ppocrv5", "imagemagick-conversion", "compress-image"],
    "技能开发": ["darwin-skill", "skill-creator", "mcp-builder"],
    "个人助手": ["niuma-help", "daily-review", "deep-review", "self-improving-agent"],
    "企业集成": ["feishu", "dingtalk"],
    "广告投放": ["google-ads", "google-analytics", "google-search-console"],
    "浏览器": ["browser", "chrome-devtools", "use-my-browser"],
    "代码分析": ["codebase-analysis", "security-audit", "test-scaffolding", "dependency-sync"],
    "检索发现": ["find-skills", "model-discovery", "spec-discovery", "docs-navigation"],
    "女娲系列": ["nuwa-skill"],
}

TRIGGER_KEYWORDS = {
    "图片": ["生成图片", "画图", "文生图", "image", "图片", "作图"],
    "PPT": ["PPT", "幻灯片", "演示文稿", "presentation", "slide"],
    "Excel": ["Excel", "表格", "spreadsheet", "数据处理"],
    "PDF": ["PDF", "pdf", "提取文本"],
    "翻译": ["翻译", "translate", "deepl"],
    "文章": ["写文章", "写文案", "blog", "文章"],
    "搜索": ["搜索", "查一下", "找信息", "search"],
    "自动化": ["自动化", "workflow", "工作流"],
    "Skill": ["创建skill", "造个skill", "skill"],
    "前端": ["前端", "网页", "开发", "frontend"],
    "数据": ["数据分析", "数据可视化", "data analysis"],
    "PRD": ["PRD", "产品需求", "需求文档"],
    "飞书": ["飞书", "feishu"],
    "钉钉": ["钉钉", "dingtalk"],
}

def extract_frontmatter(content):
    match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if match:
        fm = {}
        for line in match.group(1).split('\n'):
            if ':' in line:
                key, val = line.split(':', 1)
                fm[key.strip()] = val.strip().strip('"').strip("'")
        return fm
    return {}

def infer_category(skill_name, skill_dir):
    for category, keywords in CATEGORY_RULES.items():
        for kw in keywords:
            if kw in skill_name.lower():
                return category
    return "其他工具"

def infer_trigger_words(name, description):
    triggers = []
    name_clean = name.replace('-', ' ').replace('_', ' ').lower()
    triggers.append(name_clean)

    desc_lower = description.lower()
    name_lower = name.lower()

    for category, keywords in TRIGGER_KEYWORDS.items():
        for kw in keywords:
            if kw.lower() in desc_lower or kw.lower() in name_lower:
                triggers.append(kw)

    return list(set(triggers))[:10]

def scan_skills():
    skills = []
    categories = {}

    for skill_dir in SKILLS_DIR.iterdir():
        if not skill_dir.is_dir():
            continue
        if skill_dir.is_symlink():
            continue

        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            continue

        try:
            content = skill_md.read_text(encoding='utf-8')
            fm = extract_frontmatter(content)

            name = fm.get('name', skill_dir.name)
            description = fm.get('description', '')
            description_short = description[:500] if description else ''

            category = infer_category(name, str(skill_dir))
            trigger_words = infer_trigger_words(name, description)

            skill_info = {
                "name": name,
                "dir": skill_dir.name,
                "path": str(skill_dir),
                "description": description_short,
                "category": category,
                "trigger_words": trigger_words,
                "scanned_at": datetime.now().isoformat()
            }

            skills.append(skill_info)

            if category not in categories:
                categories[category] = []
            categories[category].append(name)

        except Exception as e:
            print(f"Error scanning {skill_dir}: {e}")
            continue

    return {
        "updated": datetime.now().isoformat(),
        "skills_count": len(skills),
        "categories": categories,
        "skills": skills
    }

def main():
    print("Scanning skills...")

    registry = scan_skills()

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(registry, f, ensure_ascii=False, indent=2)

    print(f"Done! Found {registry['skills_count']} skills in {len(registry['categories'])} categories")
    print(f"Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
