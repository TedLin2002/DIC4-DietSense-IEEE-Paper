# Overleaf + MCP 設定指南

本專案使用社群版 MCP server [`@mjyoo2/overleaf-mcp`](https://github.com/mjyoo2/OverleafMCP)（MIT），透過 **Overleaf Git integration** 讓 Claude Code 直接讀寫 Overleaf 上的論文。

```text
Claude Code ──MCP──► @mjyoo2/overleaf-mcp ──git (token)──► Overleaf 專案
     │                                                     ▲
     └── git push ──► GitHub（版本主幹，含 openspec/）       │ git remote "overleaf"
                           └────────────── 本機 repo ──────┘
```

## 0. 先決條件

| 項目 | 說明 |
|---|---|
| Overleaf 帳號 | Git integration 需要付費方案或學校機構授權。沒有的話請直接看第 4 節（zip 上傳）。 |
| Node.js ≥ 18 | 用來以 `npx` 啟動 MCP server |
| Claude Code | 本 repo 根目錄的 `.mcp.json` 會自動被偵測 |

## 1. 在 Overleaf 建立專案

1. 執行 `sh scripts/make-overleaf-zip.sh`，產生 `dist/dietsense-ieee-overleaf.zip`。
2. Overleaf → **New Project → Upload Project** → 選擇 zip。
3. 開啟專案後確認 **Menu → Main document = `main.tex`**、Compiler = **pdfLaTeX**，按 Recompile。
4. 專案網址 `https://www.overleaf.com/project/<PROJECT_ID>` 中的 `<PROJECT_ID>` 就是 Project ID。

> 有 GitHub 同步權限的話，也可以用 **New Project → Import from GitHub** 直接匯入本 repo，但 IEEEtran 主檔在 `paper/` 子目錄，需手動把 Main document 指到 `paper/main.tex`。建議還是用 zip，讓 Overleaf 專案根目錄就是 `paper/`。

## 2. 建立 Git token

Overleaf → **Account Settings → Git Integration → Create Token**。Token 以 `olp_` 開頭，例如 `olp_YOUR_TOKEN`（佔位字串）。

**Token 擁有整個專案的讀寫權限，絕對不要 commit。** 把它存成本機檔案：

```powershell
# PowerShell（只需做一次）
New-Item -ItemType Directory -Force "$env:USERPROFILE\.overleaf" | Out-Null
Set-Content -NoNewline -Encoding ascii "$env:USERPROFILE\.overleaf\dietsense.token" "olp_YOUR_TOKEN"
[Environment]::SetEnvironmentVariable("OVERLEAF_PROJECT_ID", "<PROJECT_ID>", "User")
[Environment]::SetEnvironmentVariable("OVERLEAF_GIT_TOKEN_FILE", "$env:USERPROFILE\.overleaf\dietsense.token", "User")
```

設定完重新開啟終端機，再啟動 Claude Code。

## 3. 在 Claude Code 中使用

`.mcp.json` 已設定好（Windows 使用 `cmd /c npx`）：

```json
{
  "mcpServers": {
    "overleaf": {
      "command": "cmd",
      "args": ["/c", "npx", "-y", "@mjyoo2/overleaf-mcp"],
      "env": {
        "OVERLEAF_PROJECT_ID": "${OVERLEAF_PROJECT_ID}",
        "OVERLEAF_GIT_TOKEN_FILE": "${OVERLEAF_GIT_TOKEN_FILE}"
      }
    }
  }
}
```

在 repo 目錄執行 `claude`，第一次會詢問是否信任專案 MCP server → 允許。用 `/mcp` 確認 `overleaf` 為 connected。

MCP 提供的工具：

| Tool | 用途 |
|---|---|
| `list_projects` | 列出已設定的專案 |
| `list_files` | 列出專案檔案（預設 `.tex`） |
| `read_file` | 讀取單一檔案 |
| `get_sections` | 解析某檔的章節結構 |
| `get_section_content` | 讀取某一節內容 |
| `status_summary` | 專案狀態摘要 |
| `write_file` | 覆寫檔案並 commit 回 Overleaf |
| `write_section` | 只改某一節並 commit（新內容需包含 `\section{...}` 標題） |

範例指令（依 `openspec/.../specs/overleaf-mcp-sync/spec.md` 的流程）：

```text
> 用 overleaf MCP 讀取 sections/related_work.tex 的章節結構
> 把 Related Work 的 "Tool-Using Agents and Knowledge Grounding" 補一句 FoodKG 的限制，
  commit message 用 paper(related-work): note FoodKG limitation
```

### 同步回 GitHub

在 Overleaf（或經 MCP）修改後，把 Overleaf 加為第二個 remote，將其內容拉回 `paper/`：

```bash
git remote add overleaf https://git@git.overleaf.com/<PROJECT_ID>   # 密碼欄輸入 token
git fetch overleaf
git subtree pull --prefix=paper overleaf master --squash -m "paper: sync from Overleaf"
git push origin main
```

反方向（本機改完推到 Overleaf）：`git subtree push --prefix=paper overleaf master`。

## 4. 免費方案（沒有 Git integration）

1. `sh scripts/make-overleaf-zip.sh` → 上傳 zip（同第 1 節）。
2. 在 Overleaf 修改後，**Menu → Download → Source** 下載 zip，解壓縮覆蓋 `paper/`，再 `git commit` / `git push`。
3. MCP 無法使用；可改在本機用 Claude Code 直接編輯 `paper/*.tex`，再重新上傳 zip。

## 安全檢查

```bash
git grep -n "olp_"        # 只能出現 olp_YOUR_TOKEN / olp_... 這類佔位字串
```
