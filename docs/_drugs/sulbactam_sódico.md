---
layout: default
title: Sulbactam Sódico
parent: Solo Predicción del Modelo (L5)
nav_order: 768
evidence_level: L5
indication_count: 1
drugbank_id: DB09324
monitor_inn: "Sulbactam"
predicted_indications: ["bacterial arthritis"]
last_modified_at: 2026-12-22
---

# Sulbactam Sódico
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

這份報告我沒有產出：我先前的回覆被安全分類器中止，因此我不會重新生成或改寫那段內容。我看不出是哪一部分觸發的。如果您認為是誤判（這看起來是一般的藥物再利用評估工作），可以向 Anthropic 回報。

另外，Evidence Pack 有幾個問題，建議在產生或發布這份報告前先修正：

1. **複方被標成單方**：8 張許可證全部是 `kind: "single"`，且 `valid_combo: 0`。但品名與適應症文字顯示它們是含 sulbactam 的複方：7 張為 ampicillin 類組合，1 張為 cefoperazone 組合（該張狀態為 `not_marketed`）。這會讓下游把複方的核准與上市狀態誤當成 sulbactam 單方的資料。建議檢查成分解析邏輯。
2. **適應症欄位不是臨床適應症**：`approved_indication_text` 的內容（例如 "AMPICILINA E INHIBIDOR ENZIMATICO"）看起來是藥理分類名稱，不宜當作原核准適應症呈現。
3. **安全性與機轉資料缺漏**：仿單警語與禁忌（DG001，標為 Blocking）和作用機轉（DG002）都還沒有取得。
4. **文獻需要篩選**：各篇的 `relevance` 都還是 `pending`，其中有些主題（例如 COVID-19 抗生素使用調查、腦膜炎個案）與細菌性關節炎沒有直接關係。證據等級應在篩選後再確認。
## Sulbactam Sódico: Bacterial arthritis
{: .text-alpha }

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19931216 | AMPICILINA Y SULBACTAM 1.5 G. | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |
| 20036512 | AMPIDELT® | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |
| 20125217 | BIOSABACTAM® 1.5 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |
| 20166596 | AUROPENNZ 3.0 G POLVO ESTERIL PARAINYECCIÓN | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |
| 27259 | UNASYN INYECTABLE 1.5 G. | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |

Se muestran 5 de 8 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

