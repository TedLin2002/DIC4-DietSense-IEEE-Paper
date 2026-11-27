# Tasks

## 1. 專案骨架

- [x] 1.1 `openspec init`（Claude Code、zh-TW），撰寫 `openspec/config.yaml` 論文寫作規則 — 驗證：`openspec validate --all --strict`
- [x] 1.2 建立 `paper/main.tex`（IEEEtran conference）與 `sections/` 拆檔 — 驗證：`main.tex` 的 `\input` 全部對應實際檔案
- [x] 1.3 `.gitignore` 排除 LaTeX 中間檔與 `projects.json` — 驗證：`git status` 不出現 `.aux`、token 檔

## 2. 內容撰寫（由 DIC3 docs 轉換為英文 IEEE 論文）

- [x] 2.1 Abstract + Index Terms（依 DIC3 `00-abstract.md` IEEE 版精簡至約 230 字、移除引用）— 驗證：摘要內無 `\cite`
- [x] 2.2 I. Introduction（A–F：動機、背景、問題、限制、創新、貢獻）— 驗證：貢獻條列 4 點、目標值皆標示 expected
- [x] 2.3 II. Related Work（影像、LLM 直接估計、Agent/RAG、營養領域知識）+ 比較表 — 驗證：`tab:related` 存在
- [x] 2.4 III. System Design（設計原則、架構圖、工具表、不確定性、追問、安全、Algorithm 1）— 驗證：與 DESIGN.md §3–§8 一致
- [x] 2.5 IV. Evaluation Protocol（資料集、baseline、指標、使用者研究、預期目標表）— 驗證：`tab:eval` 存在、措辭為 target
- [x] 2.6 V. Discussion and Limitations、VI. Conclusion — 驗證：涵蓋 DESIGN.md §13 四項限制

## 3. 圖表與引用

- [x] 3.1 TikZ 架構圖 `figures/architecture.tex` — 驗證：圖例區分 LLM / 確定性模組
- [x] 3.2 `refs.bib` 由 DIC3 `references.md` 轉換（只收實際引用者）— 驗證：`scripts/check-citations.py` missing = 0、unused = 0
- [x] 3.3 演算法虛擬碼 Algorithm 1 — 驗證：門檻 0.80、追問上限 2 與 DESIGN.md 相同

## 4. Overleaf + MCP

- [x] 4.1 `.mcp.json`（以環境變數帶入 Project ID 與 token 檔路徑） 與 `docs/overleaf-mcp-setup.md` — 驗證：repo 內無真實 token
- [x] 4.2 `scripts/make-overleaf-zip.sh` 打包 — 驗證：zip 根目錄含 `main.tex`
- [x] 4.3 在 Overleaf 建立專案（上傳 zip 或 Git 匯入），確認編譯成功 — 驗證：PDF ≤ 8 頁、無 undefined reference（**需使用者帳號操作**）
- [ ] 4.4 填入 Overleaf Project ID 與 Git token，於 Claude Code 中以 MCP `get_sections` 讀取成功 — 驗證：回傳章節清單（**需使用者帳號操作**）

## 5. GitHub

- [x] 5.1 建立 GitHub repo 並 push — 驗證：repo 頁面可見 `openspec/` 與 `paper/`
- [ ] 5.2 填入作者姓名、單位與 email（目前為佔位文字）— 驗證：`main.tex` 不含 `Author Name`
- [ ] 5.3 決定目標會議並依 CFP 調整頁數與格式 — 驗證：符合 CFP 頁數上限
- [ ] 5.4 完成後 `openspec archive draft-ieee-conference-paper` — 驗證：`openspec/specs/` 出現四個 capability
