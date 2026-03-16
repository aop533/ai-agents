# ai-agents

Neko Framework 網站開發的 AI 規則與 Skill 管理 repo。

## 結構

```
ai-agents/
├── rules/              # Cursor Rules 原始 Markdown
│   ├── rules.md        # Neko 核心規範
│   ├── website.md      # 從零建立網站
│   └── convert.md      # 靜態網站轉換
├── skills/             # Claude Skill 原始檔
│   ├── rules/
│   │   └── SKILL.md
│   ├── website/
│   │   └── SKILL.md
│   └── convert/
│       └── SKILL.md
├── scripts/
│   ├── build-claude.py # 打包成 .skill
│   └── build-cursor.py # 轉換成 .mdc
└── dist/               # 打包輸出（自動產生，不進 git）
    ├── claude/         # *.skill
    └── cursor/         # *.mdc
```

## Skill 說明

| Skill | 用途 |
|-------|------|
| `rules` | Neko 核心規範（路由、結構、`g.*`、`neko()`）|
| `website` | 從零建立形象網站 |
| `convert` | 將靜態 HTML 轉換成 Neko 格式 |

## 使用方式

### 打包 Claude Skill
```bash
python3 scripts/build-claude.py
# 輸出到 dist/claude/*.skill
```

### 轉換 Cursor Rules
```bash
python3 scripts/build-cursor.py
# 輸出到 dist/cursor/*.mdc
```

## 更新流程

1. 修改 `skills/{name}/SKILL.md`
2. 執行對應的 build 腳本
3. commit + push
