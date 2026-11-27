## Purpose

定義 DietSense IEEE 會議論文初稿的版型、章節結構、篇幅與寫作規範，確保初稿可直接在 Overleaf 編譯並符合 IEEE 會議格式。

## ADDED Requirements

### Requirement: IEEE 會議版型

論文 SHALL 使用 `\documentclass[conference]{IEEEtran}`，雙欄排版，並 MUST 能以 Overleaf 預設的 pdfLaTeX + BibTeX 編譯成功、無 undefined reference。

#### Scenario: Overleaf 編譯

- **WHEN** 將 `paper/` 上傳或同步至 Overleaf，主文件設為 `main.tex`
- **THEN** 編譯產生 PDF，且 log 中沒有 `undefined citation` 或 `undefined reference` 警告

### Requirement: 章節結構

論文 SHALL 依序包含：Title、Author block、Abstract、Index Terms、I. Introduction、II. Related Work、III. System Design、IV. Evaluation Protocol、V. Discussion and Limitations、VI. Conclusion、References。

#### Scenario: 章節齊全

- **WHEN** 以 MCP `get_sections` 讀取 `main.tex` 與 `sections/*.tex`
- **THEN** 上述每個章節都存在且順序正確

### Requirement: 摘要規範

Abstract SHALL 為單段、約 200–250 字，依序涵蓋問題、既有限制、方法、評估設計與預期貢獻，且 MUST NOT 含引用標記。

#### Scenario: 摘要無引用

- **WHEN** 檢查 `\begin{abstract}` 區塊
- **THEN** 其中不含 `\cite`

### Requirement: 預期成果不得寫成結果

所有數值目標（±20% 內 ≥ 75%、比通用 LLM 高 ≥ 15 個百分點、記錄時間 −50%、SUS ≥ 70）SHALL 以 "expected"、"target" 或 "hypothesis" 措辭呈現，論文 MUST NOT 宣稱已取得任何實驗結果。

#### Scenario: 目標措辭

- **WHEN** 論文提到 75% 或 SUS 70 等目標值
- **THEN** 同一句中出現 target / expected / hypothesis 等字眼

### Requirement: 篇幅

論文本文 SHALL 控制在 6 頁左右，含參考文獻 MUST NOT 超過 8 頁。

#### Scenario: 頁數檢查

- **WHEN** Overleaf 編譯完成
- **THEN** PDF 總頁數 ≤ 8
