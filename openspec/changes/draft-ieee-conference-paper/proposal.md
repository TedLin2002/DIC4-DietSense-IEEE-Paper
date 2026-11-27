# Proposal

## Why

DIC3 已完成 DietSense 的 Proposal（DESIGN.md、摘要、緒論、相關研究、已查證文獻與 OpenSpec 系統規格），但內容分散在多份中文 Markdown 與 Word/PPT，不符合學術投稿格式。DIC4 要把這些內容轉成一份**可直接在 Overleaf 編譯的 IEEE 會議論文初稿**，並以 MCP 讓 AI 助理能直接讀寫 Overleaf 專案、以 OpenSpec 把「論文必須長什麼樣」寫成可驗證的規格，所有原始碼版本控管於 GitHub。

## What Changes

- 新增 `paper/`：IEEEtran conference 格式 LaTeX 專案（`main.tex`、`sections/*.tex`、`refs.bib`、TikZ 架構圖、演算法虛擬碼）。
- 新增論文章節：Abstract、Index Terms、I. Introduction、II. Related Work（含 Article Summary Table）、III. System Design、IV. Evaluation Protocol、V. Discussion and Limitations、VI. Conclusion、References。
- 新增 `refs.bib`：由 DIC3 `references.md` 轉換為 BibTeX，只收錄論文實際引用的文獻。
- 新增 Overleaf MCP 設定範本（`.mcp.json`（以環境變數帶入 Project ID 與 token 檔路徑）、`docs/overleaf-mcp-setup.md`），使用 `@mjyoo2/overleaf-mcp`，透過 Overleaf Git integration 讀寫章節。
- 新增 `scripts/`：打包 Overleaf 上傳用 zip、檢查引用完整性的腳本。

## Capabilities

### New Capabilities

- `paper-structure`: IEEE 會議論文的版型、章節結構、篇幅與「預期成果非實驗結果」的寫作規範。
- `citation-integrity`: 引用必須可追溯到已查證文獻，`\cite` 與 `refs.bib` 一致，不得引用未確認數字。
- `figures-and-algorithms`: 系統架構圖、表格與演算法虛擬碼的呈現規範，須與 DIC3 DESIGN.md 一致。
- `overleaf-mcp-sync`: 透過 MCP 與 Overleaf 專案同步（讀取章節、逐節寫回、commit message 規範）以及 GitHub 鏡像流程。

### Modified Capabilities

（無，本 repo 首次建立規格。）

## Out of Scope

- 實作 DietSense 系統或產生任何實驗數據（論文只寫評估協定與預期成果）。
- 真正投稿到特定會議（初稿以通用 IEEE conference 格式撰寫，投稿前再依 CFP 調整）。
- 中文版論文。

## Impact

- 依賴：Overleaf 帳號（Git integration 需付費方案或機構授權；免費方案可改用 zip 上傳）、Node.js（執行 MCP server）、GitHub。
- 上游：DIC3 repo 內容若更新，需同步檢查本論文數字與引用。
