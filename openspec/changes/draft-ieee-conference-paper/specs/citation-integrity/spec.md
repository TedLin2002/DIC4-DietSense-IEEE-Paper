## Purpose

確保論文中每一則引用都可追溯到已查證的文獻，避免重蹈 DIC3 初稿虛構文獻的問題。

## ADDED Requirements

### Requirement: 引用來源限制

`refs.bib` 中的每一筆文獻 SHALL 對應 DIC3 `docs/references.md` 中的一筆編號（S/D/A），並 MUST 以 `note` 或 key 保留原編號以利追溯。

#### Scenario: 可追溯

- **WHEN** 審閱 `refs.bib` 任一筆
- **THEN** 能在 DIC3 `references.md` 找到相同作者、年份與 DOI/arXiv 編號

### Requirement: 未確認數字不得引用

對標記為 🟡 的文獻，論文 SHALL 只引用其書目或一般性陳述，MUST NOT 引用其中未於一手來源確認的數字；未經同儕審查且數字不明的來源（S5）MUST NOT 引用。

#### Scenario: 未確認文獻

- **WHEN** 論文引用 IOM DRI 報告（D5）
- **THEN** 只用於說明 AMDR 的存在與用途，或所引數值與 FNB 官方摘要表一致

### Requirement: 引用一致性

論文中每個 `\cite{key}` SHALL 在 `refs.bib` 中存在，且 `refs.bib` 中 MUST NOT 有未被引用的條目。

#### Scenario: 自動檢查

- **WHEN** 執行 `python scripts/check-citations.py`
- **THEN** 回報 missing = 0、unused = 0，且 `\ref` 對應的 `\label` 全部存在
