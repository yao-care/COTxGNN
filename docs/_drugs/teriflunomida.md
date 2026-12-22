---
layout: default
title: Teriflunomida
parent: Solo usos conocidos (sin nuevas predicciones)
nav_order: 804
drugbank_id: DB08880
last_modified_at: 2026-12-22
predicted_indications: []
indication_count: 0
evidence_level: N/A
---

# Teriflunomida
{: .fs-9 }

Nivel de evidencia: **N/A** | Indicaciones predichas: **0** 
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

先前的回覆被安全分類器中止，因此我不會重新產生那份內容，改寫版本也不會。我看不到是哪一部分觸發了中止；這不是工具或 API 錯誤。

不過，這份 Evidence Pack 有幾個資料問題，建議先在資料流程中修正：

1. **`predicted_indications` 是空陣列**：沒有主要預測適應症，標題、摘要、TxGNN 分數、臨床試驗和文獻章節都缺少依據，不應自行補上疾病。
2. **`approved_indication_text` 只有成分名稱**：5 筆許可證的值都是 "TERIFLUNOMIDA"，並非適應症文字，可能是欄位對應錯誤。請檢查 INVIMA 資料的擷取程式。
3. **安全性資料缺漏**：仿單的警語和禁忌尚未取得（DG001，標記為 Blocking）。DDI 查詢結果為 `not_found`，不代表沒有交互作用。
4. **作用機轉缺漏**（DG002）：`original_moa` 沒有資料。
5. **劑型分組重複**：`dosage_forms_by_route` 中的 "Oral" 出現兩次，可合併為一組。

建議在流程中加一道檢查：`predicted_indications` 為空時，直接略過該藥品，不送去產生報告。
## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20056290 | AUBAGIO® | TABLETA RECUBIERTA | TERIFLUNOMIDA | Vigente |
| 20194846 | BLUMADIZ ® 14 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | TERIFLUNOMIDA | Vigente |
| 20240967 | TREEFLUDA® 14 MG TABLETAS | TABLETA | TERIFLUNOMIDA | Vigente |
| 20196928 | TERIFLUNOMIDA 14 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | TERIFLUNOMIDA | Vigente |
| 20207763 | TEFLUMID® 14 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | TERIFLUNOMIDA | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

