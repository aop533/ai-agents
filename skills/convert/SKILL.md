---
name: convert
description: 將現有靜態網站（HTML/CSS/JS）轉換成 Neko Framework 格式。當使用者提供靜態網站檔案、說「幫我轉換這個網站」、「把這個 HTML 轉成 Neko」或上傳現有網頁檔案時，啟用此 Skill。
---

# Neko Convert — 靜態網站轉換

## 執行流程

1. **接收檔案**
   使用者提供靜態網站的 HTML / CSS / JS 檔案（單檔或多檔）

2. **規則參考**
   讀取 `neko-rules` Skill，取得路由、檔案結構、靜/動態、`g.*`、`neko()` 規範

3. **掃描分析**
   - 列出所有檔案
   - 識別跨頁共用區塊
   - 識別動態資料（聯絡資訊、列表等）

4. **產生輸出**
   依序輸出所有轉換後的檔案

---

## 檔案對照表

| 原始檔案 | 轉換後位置 |
|---------|-----------|
| `*.css` | `public/css/*.css` |
| `*.js` | `public/js/*.js` |
| `images/*` | `public/images/*` |
| `index.html` | `pages/i18n/index.html` |
| `about.html` | `pages/i18n/about/index.html` |
| `service.html` | `pages/i18n/services/service-list.html` |
| `gallery.html` | `pages/i18n/gallery/index.html` |
| `contact.html` | `pages/i18n/contact/index.html` ＋ Controller 路由 |
| 其他 `xxx.html` | `pages/i18n/xxx/index.html` |

---

## 共用區塊拆解

掃描所有 HTML，**出現在兩個頁面以上的區塊**拆出來建立新檔案放到 `components/`，原位置替換成 `{% include %}`。

| 常見區塊 | 拆解到 |
|---------|--------|
| `<header>` / 導覽列 | `components/header.html` |
| `<footer>` | `components/footer.html` |
| Banner / Hero | `components/banner.html` |
| 任何其他重複區塊 | `components/{name}.html` |

---

## 動態資料替換規則

| 原始靜態內容 | 替換為 |
|------------|--------|
| 寫死的電話號碼 | `g.web.contacts.phone\|join(';')` |
| 寫死的地址 | `g.web.contacts.address` |
| 寫死的 Email | `g.web.contacts.email` |
| 寫死的網站名稱 | `g.web.title` |
| Google Maps iframe | `g.web.contacts.map_embed` |
| `<title>` 等 SEO 標籤 | `{% do parseSeo() %}` + `g.seo.*` |
| 寫死的服務列表 | `neko('services@services.app')` |
| 寫死的產品列表 | `neko('services@products.app')` |
| 寫死的新聞列表 | `neko('services@bulletins.app')` |
| 寫死的文章列表 | `neko('services@articles.app')` |
| 版型結構、文案、CSS class | 保留靜態，不替換 |

---

## 每個 HTML 的轉換步驟

1. 加上模板繼承（`{% extends %}`）
2. 移除共用區塊，替換成 `{% include %}`
3. 將 `<head>` SEO 替換成 `{% do parseSeo() %}`
4. 識別動態資料並替換
5. 主體內容包在 `{%block content%} ... {%endblock%}`
6. `contact.html` 的表單 action 指向 `/contact/inquiry`
