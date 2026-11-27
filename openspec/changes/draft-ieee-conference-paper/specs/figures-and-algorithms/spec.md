## Purpose

規範論文中的圖、表與演算法，使其與 DIC3 DESIGN.md 的系統設計一致，並能以純文字形式被 AI 透過 MCP 修改。

## ADDED Requirements

### Requirement: 系統架構圖

論文 SHALL 包含一張以 TikZ 繪製的系統架構圖，呈現 ①–⑧ 八個模組（User/Scenario、Input Processing、Planner Agent、Data Retrieval、Analytics Engine、Domain Knowledge、Decision、Output）及其資料流，並 MUST 區分「LLM 負責」與「確定性工具 / 規則負責」的模組。

#### Scenario: 責任區分

- **WHEN** 讀者檢視架構圖
- **THEN** 能從顏色或圖例分辨 LLM 模組與確定性模組

### Requirement: 演算法虛擬碼

論文 SHALL 以 `algorithm` + `algpseudocode` 呈現 DietSense 的記錄與建議流程，內容 MUST 與 DESIGN.md §8 Algorithm 1 一致（含信心門檻 0.80、追問上限 2 輪、安全檢查）。

#### Scenario: 參數一致

- **WHEN** 比對論文 Algorithm 1 與 DESIGN.md §8
- **THEN** 門檻值、迴圈上限與步驟順序相同

### Requirement: 必要表格

論文 SHALL 至少包含：(1) 相關研究比較表（Article Summary / feature comparison）、(2) 白名單工具表、(3) 評估協定表（baseline、指標、預期目標）。

#### Scenario: 表格可引用

- **WHEN** 內文提到任一表格
- **THEN** 使用 `\ref{tab:...}` 引用，且該 label 存在
