#!/usr/bin/env python3
"""
build-cursor.py
將 skills/ 目錄下的 SKILL.md 轉換成 Cursor Rules 的 .mdc 格式
輸出到 dist/cursor/

用法：
    python3 scripts/build-cursor.py
"""

import os
import re

SKILLS_DIR = os.path.join(os.path.dirname(__file__), '..', 'skills')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'dist', 'cursor')


def find_skills(base_dir):
    """遞迴找出所有含 SKILL.md 的目錄"""
    found = []
    for root, dirs, files in os.walk(base_dir):
        if 'SKILL.md' in files:
            found.append(root)
            dirs.clear()
    return sorted(found)


def parse_frontmatter(content):
    """從 SKILL.md 的 YAML frontmatter 取出 name 與 description"""
    match = re.match(r'^---\n(.*?)\n---\n', content, re.DOTALL)
    if not match:
        return {}, content

    meta = {}
    for line in match.group(1).splitlines():
        if ':' in line:
            key, _, value = line.partition(':')
            meta[key.strip()] = value.strip()

    body = content[match.end():].strip()
    return meta, body


def build():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    skill_paths = find_skills(SKILLS_DIR)

    for skill_path in skill_paths:
        skill_md = os.path.join(skill_path, 'SKILL.md')

        with open(skill_md, encoding='utf-8') as f:
            content = f.read()

        meta, body = parse_frontmatter(content)
        name = meta.get('name', os.path.relpath(skill_path, SKILLS_DIR).replace(os.sep, '-'))
        description = meta.get('description', '')

        mdc_frontmatter = f"---\ndescription: {description}\nglobs:\nalwaysApply: false\n---"
        mdc_content = f"{mdc_frontmatter}\n\n{body}"

        output_file = os.path.join(OUTPUT_DIR, f'{name}.mdc')
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(mdc_content)

        print(f'✓ {name}.mdc → dist/cursor/')

    print(f'\n完成，共轉換 {len(skill_paths)} 個 Rule')


if __name__ == '__main__':
    build()
