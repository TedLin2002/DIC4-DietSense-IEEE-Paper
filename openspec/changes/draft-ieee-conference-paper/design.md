# Design

## Context

- 上游內容：DIC3 repo（`DESIGN.md` 為系統設計單一事實來源；`docs/00-abstract.md`、`02-introduction.md`、`03-related-work.md`、`references.md`）。
- 目標產出：Overleaf 上可編譯的 IEEE 會議論文初稿 + GitHub 上的 OpenSpec 規格。
- 限制：本機未安裝 TeX，最終編譯以 Overleaf（pdfLaTeX）為準；Overleaf Git integration 為付費功能。

## Goals / Non-Goals

**Goals:**

- 一份 6 頁左右、結構完整、引用可追溯的英文 IEEE 會議論文初稿。
- AI 助理可透過 MCP 以「章節」為單位讀寫 Overleaf 專案。
- 規格（OpenSpec）描述論文必須滿足的條件，並可在每次修改後逐項檢查。

**Non-Goals:**

- 實驗結果、實作程式碼。
- 依特定會議 CFP 微調（初稿階段）。

## Decisions

### D1. 版型：IEEEtran `conference` 模式 + pdfLaTeX

- **選擇**：`\documentclass[conference]{IEEEtran}`，BibTeX 搭配 `IEEEtran.bst`。
- **理由**：Overleaf 內建 IEEEtran，免上傳 class 檔；IEEE 會議通用格式。
- **替代方案**：IEEE Overleaf 官方模板（內容相同，但多了範例文字需刪除）。

### D2. 章節拆檔：`main.tex` + `sections/*.tex`

- **選擇**：每個章節一個檔案，`main.tex` 以 `\input` 匯入。
- **理由**：MCP 的 `write_section` / `write_file` 以檔案或章節為單位寫回，拆檔可降低合併衝突，git diff 也更清楚。

### D3. 圖：TikZ 原生繪製

- **選擇**：系統架構圖（①–⑧ 八模組）以 TikZ 寫在 `figures/architecture.tex`。
- **理由**：純文字、可 diff、可由 AI 透過 MCP 修改；不需外部圖檔。

### D4. 引用：只用已查證文獻

- **選擇**：`refs.bib` 只收錄 DIC3 `references.md` 中標記 ✅ 的文獻；🟡 文獻（D5、D6、D18、A7、A20 等）只引用書目，不引用其中未確認的數字；S5（未同儕審查）不引用。
- **理由**：DIC3 已發現初稿有多篇虛構文獻，論文階段必須維持查證紀律。

### D5. Overleaf 同步：MCP（Overleaf Git）為主、GitHub 為版本主幹

- **選擇**：GitHub repo 為主幹；Overleaf 專案作為第二個 git remote（`overleaf`），MCP server `@mjyoo2/overleaf-mcp` 透過 Overleaf Git token 讀寫。免費方案則以 `scripts/make-overleaf-zip.sh` 打包上傳。
- **理由**：Overleaf 的 Git 與 GitHub 同步皆需付費；保留 zip 路徑確保任何帳號都能使用。
- **安全**：Git token 只放在本機 `projects.json` 或環境變數，`.gitignore` 排除，repo 只放以環境變數引用的 `.mcp.json`。

## Risks / Trade-offs

- [本機無法編譯] → 以 Overleaf 編譯為準；`scripts/check-citations.py` 先在本機檢查 `\cite` 與 bib 一致、`\ref` 與 `\label` 一致。
- [Overleaf 與 GitHub 兩邊同時修改造成衝突] → 約定只在一邊編輯；MCP 寫回前先 `status_summary`。
- [Token 外洩] → 不 commit token；使用 `OVERLEAF_GIT_TOKEN_FILE`。
- [篇幅超過會議限制] → Related Work 表格使用 `table*` 並精簡欄位；投稿前再依 CFP 刪減。

## Open Questions

- 目標會議（例如 IEEE ICCE-TW、IEEE BIBM、IEEE EMBC 等）尚未決定，影響頁數與格式細節。
- 作者名單與所屬單位待填（目前為佔位文字）。
