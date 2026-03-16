---
name: rules
description: Neko Framework 專案的核心規範。當 website 或 convert 需要參考路由語法、檔案結構、靜動態資料規則、g 物件、neko() 呼叫方式時，必須讀取此 Skill。
---

# Neko Framework 核心規範

---

## 路由（`routes/web.php`）

- 所有頁面直接指向 HTML 檔案
- 唯一例外：聯絡我們固定走 Controller

```php
// 一般頁面
\Neko::router()->get('/path', 'pages/i18n/{folder}/{file}.html');

// 聯絡我們（固定，不變）
\Neko::router()->get('/contact', 'Contact\IndexController@index');
\Neko::router()->post('/contact/inquiry', 'Contact\InquiryController@submit');
```

---

## 檔案位置

產生的檔案只放在以下目錄：

```
public/
├── css/                   # 樣式檔
├── js/                    # 腳本檔
└── images/                # 圖片

resources/views/web/
├── components/            # 可重用元件
└── pages/i18n/            # 各頁面
    ├── index.html                    # 首頁
    ├── {page}/index.html             # 單一頁面
    ├── {page}/{page}-list.html       # 列表頁
    └── {page}/{page}-detail.html     # 詳情頁
```

---

## 模板規範

### 繼承
```twig
{% extends "web/layouts/frame.html" %}      {# 含 banner #}
{% extends "web/layouts/no-banner.html" %}  {# 無 banner #}
{% extends "web/layouts/no-frame.html" %}   {# 無框架 #}

{%block content%}
  <!-- 頁面專屬內容 -->
{%endblock%}
```

### 可用元件
```twig
{% include "web/components/header.html" %}
{% include "web/components/footer.html" %}
{% include "web/components/banner.html" %}
{% include "web/components/contact.html" %}
{% include "web/components/breadcrumb.html" %}
{% include "web/components/faq.html" %}
{% include "web/components/paging.html" %}
{% include "web/components/statistics.html" %}
{% include "web/components/client-speak.html" %}
{% include "web/components/GDPR.html" %}
```

---

## 靜態 vs 動態

| 類型 | 判斷原則 | 寫法 |
|------|---------|------|
| 靜態 | 版型結構、文案、Slogan、CSS class | 直接寫在 Twig |
| 動態 | 可變資料、聯絡資訊、列表 | `g.*` 或 `neko()` |

---

## 動態資料

### 全域 `g` 物件

| 變數 | 說明 |
|------|------|
| `g.web.title` | 網站名稱 |
| `g.web.contacts.address` | 地址 |
| `g.web.contacts.phone\|join(';')` | 電話 |
| `g.web.contacts.map_embed` | Google Maps embed |
| `g.seo.title\|default(g.web.title)` | SEO 標題 |
| `g.seo.description` | SEO 描述 |
| `g.seo.keywords` | SEO 關鍵字 |
| `g.url` | 當前頁面 URL |

SEO 必須在模板頂部呼叫：`{% do parseSeo() %}`

### `neko()` 模組

| 模組 | 用途 |
|------|------|
| `services@services.app` | 服務 |
| `services@products.app` | 產品 |
| `services@articles.app` | 文章／部落格 |
| `services@bulletins.app` | 最新消息／新聞 |
| `services@FAQs.app` | 常見問題 |
| `services@hashtags.app` | 標籤 |
| `services@articles.categories.app` | 文章分類（tree） |
| `services@services.categories.app` | 服務分類（tree） |

### `neko()` 呼叫模式

| 用途 | 寫法 |
|------|------|
| 列表 | `.gate('lists').list({ is_enable:1 })` |
| 列表＋分頁 | `.gate('lists').present(query, 10)` |
| 分類樹 | `.gate('lists').list({ 'boss_id': 'xxx' })` |
| 單筆詳情 | `.gate('main').present(inputs.post_id)` |

- `inputs` = 框架自動解析的 URL 參數（`inputs.post_id`、`inputs.page` 等）
- `query` = 自定義參數物件，使用前先 `{% set query = { ... } %}`

---

## 輸出格式

每次產生頁面依序輸出：

1. **靜動態分析表**（欄位 / 類型 / 來源）
2. **路由片段**
3. **Twig 模板**（檔案路徑標在頂部注釋，動態欄位加 `{# 動態：來源 #}`）
