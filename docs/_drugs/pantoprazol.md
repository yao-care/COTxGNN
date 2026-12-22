---
layout: default
title: Pantoprazol
parent: Solo Predicción del Modelo (L5)
nav_order: 645
evidence_level: L5
indication_count: 1
drugbank_id: DB00213
monitor_inn: "Pantoprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-12-23
---

# Pantoprazol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
{: .fs-6 .fw-300 }

---

## Índice
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Informe de evaluación farmacéutica

</div>

我沒有產出這份報告。系統通知我，上一則回覆被安全分類器攔下，並要求不得重新產生該內容（改寫也不行）。我不知道觸發原因；單就你的請求來看，它是一般的藥物再利用證據整理，我看不出明顯問題，可能是誤判。

以下是整理時值得先修正的輸入資料問題：

- **核准適應症欄位有誤**：兩張許可證的 `approved_indication_text` 都只填了「PANTOPRAZOL」（成分名），不是適應症，建議回查 INVIMA 原始資料與擷取程式。
- **仿單安全資料缺漏**：警語與禁忌症尚未取得，資料包將此列為阻斷性缺口（DG001）。
- **作用機轉缺漏**：`original_moa` 仍是空缺（DG002）。
- **劑型資料重複**：`dosage_forms_by_route` 有兩筆 `Oral`，可考慮合併；其中只有第一筆帶有腸溶包衣的描述，第二筆為遲釋錠。
- **給藥途徑比對未完成**：`route_compatibility` 仍為 `pending`，可用途徑清單是空的。

如果需要，請將這次攔截回報給系統維護者，附上這份資料包，方便確認是否為誤判。
## Pantoprazol: Duodenal obstruction
{: .text-alpha }

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

