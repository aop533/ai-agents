#!/usr/bin/env python3
"""
build-claude.py
將 skills/ 目錄下的每個 Skill 打包成 Claude 的 .skill 檔案
輸出到 dist/claude/

合併邏輯：
  website 和 convert 打包時，自動將 rules/SKILL.md 內容附加進去
  rules 本身也單獨打包（備用）

用法：
    python3 scripts/build-claude.py
"""

import zipfile
import os
import re

SKILLS_DIR = os.path.join(os.path.dirname(__file__), '..', 'skills')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'dist', 'claude')

# 需要合併 rules 的 Skill 目錄名稱
MERGE_RULES_INTO = ['website', 'convert']


def find_skills(base_dir):
    """遞迴找出所有含 SKILL.md 的目錄"""
    found = []
    for root, dirs, files in os.walk(base_dir):
        if 'SKILL.md' in files:
            found.append(root)
            dirs.clear()
    return sorted(found)


def get_skill_name(skill_path):
    """從 SKILL.md frontmatter 取出 name，找不到就用目錄名"""
    skill_md = os.path.join(skill_path, 'SKILL.md')
    with open(skill_md, encoding='utf-8') as f:
        content = f.read()
    match = re.search(r'^name:\s*(.+)$', content, re.MULTILINE)
    if match:
        return match.group(1).strip()
    return os.path.basename(skill_path)


def get_rules_body():
    """取得 rules/SKILL.md 去除 frontmatter 後的內容"""
    rules_md = os.path.join(SKILLS_DIR, 'rules', 'SKILL.md')
    with open(rules_md, encoding='utf-8') as f:
        content = f.read()
    # 移除 YAML frontmatter
    body = re.sub(r'^---\n.*?\n---\n', '', content, flags=re.DOTALL).strip()
    return body


def build():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    skill_paths = find_skills(SKILLS_DIR)
    rules_body = get_rules_body()

    for skill_path in skill_paths:
        skill_name = get_skill_name(skill_path)
        dir_name = os.path.basename(skill_path)
        output_file = os.path.join(OUTPUT_DIR, f'{skill_name}.skill')

        # 讀取原始 SKILL.md
        skill_md_path = os.path.join(skill_path, 'SKILL.md')
        with open(skill_md_path, encoding='utf-8') as f:
            skill_content = f.read()

        # 若需要合併 rules，附加到 SKILL.md 末尾
        if dir_name in MERGE_RULES_INTO:
            merged_content = skill_content.rstrip() + '\n\n---\n\n## Neko 核心規範\n\n' + rules_body
        else:
            merged_content = skill_content

        with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as zf:
            # 寫入（可能已合併的）SKILL.md
            zf.writestr(f'{skill_name}/SKILL.md', merged_content.encode('utf-8'))

            # 寫入其他檔案（references/ 等）
            for root, dirs, files in os.walk(skill_path):
                for file in files:
                    if file == 'SKILL.md':
                        continue  # 已處理
                    filepath = os.path.join(root, file)
                    arcname = os.path.join(
                        skill_name,
                        os.path.relpath(filepath, skill_path)
                    )
                    zf.write(filepath, arcname)

        merged_tag = '（含 rules）' if dir_name in MERGE_RULES_INTO else ''
        print(f'✓ {skill_name}.skill {merged_tag}→ dist/claude/')

    print(f'\n完成，共打包 {len(skill_paths)} 個 Skill')


if __name__ == '__main__':
    build()
