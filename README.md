# DIC4 — DietSense IEEE Conference Paper Draft（Overleaf + MCP + OpenSpec）

> DIC4 作業：overleaf draft for conference using MCP and openspec
> 1. Overleaf draft for IEEE conference → `paper/`
> 2. OpenSpec on GitHub → `openspec/`

把 DIC3 的 DietSense Proposal（[DIC3 repo](https://github.com/TedLin2002/DIC3-DietSense-Proposal)）改寫成 **IEEE 會議論文初稿**：

**DietSense: A Data-Grounded and Safety-Aware Conversational AI Agent for Personalized Dietary Assessment and Weight Management**

## Repository 結構

```text
paper/                          ← Overleaf 專案根目錄（上傳這個資料夾）
  main.tex                      IEEEtran conference 主檔
  sections/                     abstract / introduction / related_work /
                                system_design / evaluation / discussion / conclusion
  figures/architecture.tex      ①–⑧ 八模組架構圖（TikZ）
  refs.bib                      42 筆文獻，皆對應 DIC3 references.md（note 欄保留原編號）
openspec/
  config.yaml                   論文寫作規則（預期成果≠結果、只引用已查證文獻）
  changes/draft-ieee-conference-paper/
    proposal.md                 Why / What / Capabilities / Out of scope
    design.md                   決策 D1–D5（版型、拆檔、TikZ、引用、Overleaf 同步）
    specs/paper-structure/      版型、章節、摘要、篇幅
    specs/citation-integrity/   引用可追溯、不引用未確認數字
    specs/figures-and-algorithms/ 架構圖、Algorithm 1、必要表格
    specs/overleaf-mcp-sync/    MCP 讀寫流程、token 安全、GitHub 鏡像
    tasks.md                    任務清單與驗證方式
.mcp.json                       Overleaf MCP server（@mjyoo2/overleaf-mcp），以環境變數讀 token
docs/overleaf-mcp-setup.md      Overleaf + MCP 設定步驟
scripts/
  check-citations.py            檢查 \cite↔bib、\ref↔\label、摘要無引用
  make-overleaf-zip.sh          打包 paper/ 為 Overleaf 上傳用 zip
```

## 論文結構

| 章節 | 內容 | 來源（DIC3） |
|---|---|---|
| Abstract / Index Terms | 約 200 字，無引用 | `docs/00-abstract.md` |
| I. Introduction | 動機、背景、P1–P4、既有限制、4 項貢獻 | `docs/02-introduction.md` |
| II. Related Work | 影像、LLM 直接估計、Agent/RAG、營養領域知識、Table I 比較表 | `docs/03-related-work.md` |
| III. System Design | 設計原則、Fig. 1 架構、Table II 工具白名單、式 (1)(2)、追問、安全、Algorithm 1 | `DESIGN.md` §3–§8 |
| IV. Evaluation Protocol | 500 筆資料集、B1–B4、H1–H3、Table III 指標與目標 | `DESIGN.md` §11 |
| V. Discussion and Limitations | 責任分離、數量 vs 品質、5 項限制 | `DESIGN.md` §13、`docs/01-deep-research.md` |
| VI. Conclusion | | |

## 快速開始

```bash
# 1. 規格驗證
npm install -g @fission-ai/openspec
openspec validate --all --strict
openspec show draft-ieee-conference-paper

# 2. 引用檢查
python scripts/check-citations.py        # missing=0, unused=0, undefined labels=0

# 3. 上傳 Overleaf（免費方案）
sh scripts/make-overleaf-zip.sh           # → dist/dietsense-ieee-overleaf.zip
# Overleaf → New Project → Upload Project → Recompile（pdfLaTeX）
```

用 MCP 讓 Claude Code 直接編輯 Overleaf：見 [`docs/overleaf-mcp-setup.md`](docs/overleaf-mcp-setup.md)。

## Spec-Driven 寫作流程

```text
DIC3 DESIGN.md + docs/  →  proposal.md（為什麼改寫成論文）
                        →  specs/（論文必須滿足什麼：SHALL + Scenario）
                        →  design.md（怎麼做：IEEEtran、拆檔、TikZ、MCP）
                        →  tasks.md  →  paper/*.tex
                        →  Overleaf（MCP 逐節修改） ⇄ GitHub
                        →  openspec archive draft-ieee-conference-paper
```

## 狀態

- Overleaf 編譯通過（pdfLaTeX，6 頁，無錯誤）。
- 論文為**初稿**：作者姓名、單位為佔位文字（`main.tex` 的 `TODO(author)`）。
- 目標會議未定；投稿前依 CFP 調整頁數與格式。
- 所有數值（±20% 內 ≥ 75%、比通用 LLM 高 ≥ 15 個百分點、記錄時間 −50%、SUS ≥ 70）皆為 **hypotheses / expected outcomes**，不是實驗結果。
