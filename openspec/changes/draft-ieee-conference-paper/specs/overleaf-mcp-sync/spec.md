## Purpose

定義 AI 助理透過 MCP 與 Overleaf 專案同步論文的方式，以及 GitHub 作為版本主幹的流程與安全要求。

## ADDED Requirements

### Requirement: MCP 連線設定

專案 SHALL 提供 Overleaf MCP server（`@mjyoo2/overleaf-mcp`）的設定範本 `.mcp.json`（以環境變數帶入 Project ID 與 token 檔路徑） 與說明文件 `docs/overleaf-mcp-setup.md`，並 MUST NOT 在 repo 中包含任何 Overleaf Git token 或 `projects.json`。

#### Scenario: 不外洩 token

- **WHEN** 執行 `git grep olp_`
- **THEN** 只出現在範本的佔位字串（如 `olp_YOUR_TOKEN`），不出現真實 token

### Requirement: 章節級讀寫

透過 MCP 修改論文時，AI 助理 SHALL 先以 `get_sections` / `get_section_content` 讀取現況，再以 `write_section` 或 `write_file` 寫回，且每次寫回 MUST 附有描述性 commit message（格式：`paper(<section>): <變更摘要>`）。

#### Scenario: 修改 Related Work

- **WHEN** 使用者要求「在 Related Work 補一段 RAG 的文獻」
- **THEN** AI 先讀取 `sections/related_work.tex` 的對應章節，再寫回並使用 commit message `paper(related-work): add RAG paragraph`

### Requirement: GitHub 主幹與 Overleaf 鏡像

GitHub repo SHALL 為版本主幹；Overleaf 專案以 git remote `overleaf` 鏡像 `paper/` 內容。免費方案 SHALL 能以 `scripts/make-overleaf-zip.sh` 產生 zip 並用 Overleaf「Upload Project」匯入。

#### Scenario: 免費方案匯入

- **WHEN** 使用者沒有 Overleaf Git integration
- **THEN** 執行打包腳本後，以 Overleaf「New Project → Upload Project」上傳 zip 即可編譯

#### Scenario: 雙向同步

- **WHEN** 在 Overleaf 網頁上修改並 commit
- **THEN** 在本機 `git pull overleaf master` 後再 push 到 GitHub，兩邊內容一致
