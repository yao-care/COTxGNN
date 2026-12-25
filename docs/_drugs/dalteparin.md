---
layout: default
title: Dalteparin
parent: Solo Predicción del Modelo (L5)
nav_order: 192
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-23
description: "Dalteparin: nueva indicación predicha, Trombofilia por deficiencia de proteína C, autosómica recesiva (nivel de evidencia L5). Indicación original: No especificada"
monitor_inn: "dalteparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets", "pseudo-von Willebrand disease", "atypical hemolytic-uremic syndrome with thrombomodulin anomaly", "neuropathy, painful"]
---

# Dalteparin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Dalteparina: De Indicación No Especificada en el Registro a Trombofilia por Deficiencia de Proteína C, Autosómica Recesiva
{: .text-alpha }

## Resumen en Una Frase

Dalteparina es una heparina de bajo peso molecular (anticoagulante) comercializada en Colombia como Fragmin® 2500 UI solución inyectable; el texto del registro sanitario solo indica el nombre del principio activo, sin detallar una indicación.
El modelo TxGNN predice que podría ser efectiva para **trombofilia por deficiencia de proteína C (autosómica recesiva)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; la evidencia es solo la predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada (el registro solo indica "Dalteparina") |
| Nueva Indicación Predicha | Trombofilia por deficiencia de proteína C, autosómica recesiva |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dalteparin (traducción no oficial): «La dalteparina es una heparina de bajo peso molecular con propiedades antitrombóticas. Actúa potenciando la inhibición del Factor Xa y de la trombina por la antitrombina. En los seres humanos, la dalteparina potencia preferentemente la inhibición del Factor Xa de la coagulación, y solo afecta levemente al tiempo de tromboplastina parcial activada (TTPA).» Texto original en inglés: "Dalteparin is a low molecular weight heparin with antithrombotic properties. It acts by enhancing the inhibition of Factor Xa and thrombin by antithrombin. In humans, dalteparin potentiates preferentially the inhibition of coagulation Factor Xa, while only slightly affecting the activated partial thromboplastin time (APTT)." ([DailyMed: Fragmin (dalteparin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=23527b8b-9b28-4e6d-9751-33b143975ac7), versión del 2025-09-30; consultado el 2026-11-19). Según la información conocida, la dalteparina es una heparina de bajo peso molecular que potencia la antitrombina e inhibe el factor Xa, por lo que su eficacia antitrombótica es conocida y, mecanísticamente, podría ser aplicable a estados de hipercoagulabilidad como la deficiencia de proteína C.

La deficiencia de proteína C es un trastorno trombofílico: la falta de este anticoagulante natural favorece la formación de trombos. Un anticoagulante como la dalteparina es biológicamente plausible para prevenir la trombosis en este contexto. De hecho, la anticoagulación (heparinas, antagonistas de vitamina K y concentrado de proteína C) ya se utiliza en esta condición, aunque los datos disponibles no contienen evidencia específica de dalteparina.

Una precaución importante: en la deficiencia homocigota grave, los antagonistas de vitamina K (warfarina) conllevan riesgo de necrosis cutánea, por lo que el papel de la dalteparina requeriría una evaluación dedicada. Además, el puntaje de 0.9988 es solo una predicción del modelo y no equivale a evidencia clínica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para la indicación principal predicha (trombofilia por deficiencia de proteína C).

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19904162 | FRAGMIN® 5000 UI SOLUCION INYECTABLE | SOLUCION INYECTABLE | DALTEPARINA | Vigente |
| 19905001 | FRAGMIN® 2500 UI SOLUCION INYECTABLE | SOLUCION INYECTABLE | DALTEPARINA | Vigente |
| 19979363 | FRAGMIN 7500 UI ANTI-XA/ 0.3 ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | DALTEPARINA | Vigente |
| 19981427 | FRAGMIN® 10000 UIANTI FACTOR - XA / 0.4 ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | DALTEPARINA | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-dalteparin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dalteparin los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 4 |
| Titular del registro | PFIZER S.A.S. | 4 |
| Descripción ATC | DALTEPARINA | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dalteparin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (relaciones fármaco-enfermedad de TxGNN, no texto de prospecto): insuficiencia hepática, enfermedades hematológicas, trombocitopenia (incluida la trombocitopenia inducida por heparina), trastornos de la coagulación, hemofilia, deficiencia de antitrombina III, defectos plaquetarios cualitativos (incluida la trombastenia de Glanzmann), hemorragia intracraneal e intracerebral, desprendimiento de placenta, úlcera péptica activa, enfermedad inflamatoria intestinal y colitis ulcerosa, enfermedad de las vías biliares, ictericia obstructiva, endocarditis infecciosa (incluida la subaguda bacteriana), retinopatía (diabética e hipertensiva), retinitis, osteoporosis (incluida la posmenopáusica) y arteriosclerosis obliterante.
- **Interacciones farmacológicas**: se identificaron 174 interacciones en total. Entre las de nivel **mayor** se encuentran ácido acetilsalicílico, ibuprofeno, ketorolaco, fondaparinux, abciximab, acalabrutinib, deferasirox, trastuzumab emtansina, ibritumomab tiuxetán y tositumomab (con o sin I-131). Entre las de nivel **moderado** figuran fluvoxamina, fosinopril, fenfluramina, dexfenfluramina, sibutramina, sugammadex y yoduro I-123/I-131.

El texto de advertencias y contraindicaciones del prospecto de INVIMA no está disponible; se debe consultar el prospecto para la información de seguridad completa.

---

## Otras Predicciones Evaluadas

| Indicación Predicha | Puntaje TxGNN | Evidencia | Observación | Decisión |
|------|------|------|------|------|
| Trastorno primario de liberación plaquetaria | 0.9967 | L5 | Trastorno hemorrágico; el anticoagulante podría agravarlo. La puntuación proviene del modelo TxGNN (deep learning) y puede reflejar similitudes aprendidas entre enfermedades relacionadas, no evidencia biológica | Hold |
| Pseudo-enfermedad de von Willebrand | 0.9952 | L5 | Trastorno hemorrágico; sin mecanismo de beneficio y con riesgo de empeorar el sangrado | Hold |
| Síndrome hemolítico urémico atípico con anomalía de trombomodulina | 0.9934 | L5 | Vínculo débil y especulativo; el estándar es la inhibición del complemento | Hold |
| Neuropatía dolorosa | 0.9919 | L5 | Sin mecanismo plausible; el único ensayo asociado (NCT00445328, Fase 4, terminado, n=84) compara dalteparina con heparina no fraccionada para prevenir tromboembolismo venoso y no aborda dolor neuropático | Hold |

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal es biológicamente plausible, pero se apoya únicamente en el modelo (L5), sin ensayos ni publicaciones específicas de dalteparina. Además, las demás predicciones carecen de respaldo mecanístico o implican riesgo hemorrágico.

<!-- review:begin co-lic-20261105-dalteparin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario colombiano está cancelado y las demás predicciones carecen de respaldo mecanístico o implican riesgo hemorrágico." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dalteparin-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), que es un vacío de datos bloqueante para el tamizaje de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Revisión sistemática de literatura sobre heparinas de bajo peso molecular en deficiencia de proteína C
- Evaluación específica del riesgo-beneficio en deficiencia homocigota grave y de la compatibilidad de la vía de administración

<!-- review:begin co-lic-20261031-dalteparin-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Evaluar la situación regulatoria (registro cancelado) y la disponibilidad de otros productos de dalteparina en Colombia / Evaluación específica del riesgo-beneficio en deficiencia homocigota grave y de la compatibilidad de la vía de administración" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-dalteparin-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Evaluar la situación regulatoria (registro cancelado) y la disponibilidad de otros productos de dalteparina en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el único registro sanitario colombiano está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fragmin (dalteparin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=23527b8b-9b28-4e6d-9751-33b143975ac7) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

