---
layout: default
title: Megestrol Acetate
parent: Solo Predicción del Modelo (L5)
nav_order: 424
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-25
description: "Acetato de Megestrol: nueva indicación predicha, hereditary breast ovarian cancer syndrome (nivel de evidencia L5). Indicación original: MEGESTROL"
monitor_inn: "Megestrol acetate"
predicted_indications: ["hereditary breast ovarian cancer syndrome", "borderline epithelial tumor of ovary", "uterine carcinosarcoma", "placenta cancer", "ovarian clear cell adenocarcinoma", "ovarian cancer", "malignant dysgerminomatous germ cell tumor of ovary"]
---

# Megestrol Acetate
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Acetato de Megestrol: De Indicación Original (MEGESTROL) a hereditary breast ovarian cancer syndrome
{: .text-alpha }

## Resumen en Una Frase

El acetato de megestrol es una progestina sintética; en los datos del INVIMA su indicación figura solo con el texto "MEGESTROL", sin una indicación más detallada.
El modelo TxGNN predice que podría ser efectivo para el **carcinoma endometrial del cuerpo uterino**, con **1 ensayo clínico** (Fase 2, completado) y **ninguna publicación** asociada directamente a esta indicación.
Cabe aclarar que se trata de un uso hormonal ya reconocido en la práctica clínica, más que de un reposicionamiento verdaderamente novedoso.

<!-- review:begin co-lic-20261105-megestrol_acetate-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "El acetato de megestrol es una progestina sintética cuyo registro sanitario en Colombia (ya cancelado) lo identifica solo con el texto "MEGESTROL", sin una indicación más detallada." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se reformuló el texto que quedó tras la eliminación para que la frase se lea completa. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-megestrol_acetate-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MEGESTROL (el registro no detalla la indicación aprobada) |
| Nueva Indicación Predicha | Carcinoma endometrial del cuerpo uterino |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Megestrol Acetate (traducción no oficial): «Varios investigadores han informado sobre la propiedad estimulante del apetito del acetato de megestrol y su posible uso en la caquexia. Actualmente se desconoce el mecanismo preciso por el cual el acetato de megestrol produce efectos en la anorexia y la caquexia.» Texto original en inglés: "Several investigators have reported on the appetite enhancing property of megestrol acetate and its possible use in cachexia. The precise mechanism by which megestrol acetate produces effects in anorexia and cachexia is unknown at the present time." ([DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651), versión del 2026-04-14; consultado el 2026-11-19). Según el conocimiento farmacológico general, el acetato de megestrol es una progestina sintética que actúa sobre los receptores de progesterona.

El endometrio es un tejido sensible a hormonas: los estrógenos estimulan el crecimiento de las células endometriales, mientras que las progestinas ejercen efectos antiproliferativos y de diferenciación. Por eso, la terapia con progestinas es una opción hormonal establecida en el carcinoma endometrial, sobre todo en enfermedad bien diferenciada y con receptores hormonales positivos.

Conviene señalar que el único ensayo disponible evalúa megestrol como parte de un régimen combinado (con tamoxifeno), frente a temsirolimus. Además, no hay publicaciones asociadas a esta indicación en los datos compilados, por lo que la evidencia se limita a un único estudio.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00729586](https://clinicaltrials.gov/study/NCT00729586) | Fase 2 | Completado | 73 | Ensayo aleatorizado que compara temsirolimus solo frente a temsirolimus combinado con terapia hormonal (acetato de megestrol y citrato de tamoxifeno) en mujeres con cáncer endometrial avanzado, persistente o recurrente. El megestrol no es el único agente en investigación. |

---

## Informacion de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20004640 | MEGETRAL | TABLETA | MEGESTROL | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal (progestina), no citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto. Dados los antecedentes de la base de conocimiento, considerar glucemia, presión arterial, función hepática y renal, y función suprarrenal |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-megestrol_acetate-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Megestrol Acetate los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | AL PHARMA S.A.S. | 1 |
| Descripción ATC | MEGESTROL | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-megestrol_acetate-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones o precauciones según el grafo de conocimiento** (relaciones fármaco-enfermedad, no texto de prospecto): trastornos hipertensivos e hipertensión, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, hiperglucemia, diabetes mellitus, cetoacidosis diabética, insuficiencia suprarrenal y enfermedad de Addison, hipogonadismo masculino, eunucoidismo, menopausia prematura, síndrome de insensibilidad a los andrógenos y piouréter.
- **Interacciones farmacológicas**: se identificaron 100 interacciones. Las 20 mostradas son de nivel moderado y corresponden en su mayoría a antidiabéticos: acarbosa, albiglutida, alogliptina, metformina, pioglitazona, canagliflozina, clorpropamida, dapagliflozina, dulaglutida, empagliflozina, linagliptina, glimepirida, repaglinida, semaglutida, saxagliptina, sitagliptina e insulinas (aspart, degludec). También figuran aprepitant y claritromicina. El patrón sugiere vigilar el control glucémico cuando se combine con antidiabéticos.

No se dispone de texto de prospecto con advertencias y contraindicaciones; consultar el prospecto para información de seguridad adicional.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo aleatorizado de Fase 2 completado en cáncer endometrial con un régimen que incluye megestrol, y el mecanismo progestínico es coherente con la indicación. Sin embargo, la evidencia se limita a un solo estudio con megestrol como parte de una combinación.

<!-- review:begin co-lic-20261105-megestrol_acetate-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, la evidencia se limita a un solo estudio con megestrol como parte de una combinación, y el producto no tiene registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-megestrol_acetate-2 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones) para completar la evaluación de seguridad.
- Confirmar los resultados publicados del ensayo NCT00729586 y buscar literatura específica sobre megestrol en cáncer endometrial.
- Completar los datos del mecanismo de acción (por ejemplo, consultando DrugBank).
- Establecer un plan de monitoreo para pacientes con diabetes, hipertensión o enfermedad hepática o renal, y para quienes usen antidiabéticos.

<!-- review:begin co-lic-20261105-megestrol_acetate-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Definir la situación regulatoria: no hay registro vigente en Colombia, por lo que habría que evaluar un nuevo registro o la reactivación del existente. / Establecer un plan de monitoreo para pacientes con diabetes, hipertensión o enfermedad hepática o renal, y para quienes usen antidiabéticos." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-megestrol_acetate-3 -->

**Otras indicaciones predichas (referencia breve):**
- **Cáncer de ovario** (L1, ensayo Fase 3 NCT00005975, n=288): ese ensayo evaluó megestrol para los sofocos tras tratamiento de cáncer de mama, no la actividad antitumoral en cáncer de ovario. Existen estudios de Fase 2 con dosis altas en enfermedad refractaria a platino, pero el beneficio antitumoral es modesto y no es estándar de tratamiento. Requiere verificación antes de cualquier recomendación.
- **Carcinosarcoma uterino** (L4): solo evidencia indirecta (expresión de receptores y un reporte de caso).
- **Resto de predicciones** (por ejemplo, carcinoma de células transicionales endometrial, síndrome hereditario de cáncer de mama y ovario, tumor epitelial limítrofe de ovario, cáncer de placenta, adenocarcinoma de células claras de ovario, disgerminoma y tumor neuroendocrino de bajo grado del cuerpo uterino): L5 y recomendación Hold, sin ensayos ni literatura que las respalden.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-25 | «El acetato de megestrol es una progestina sintética cuyo reg…» → «El acetato de megestrol es una progestina sintética; en los …» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el producto no tiene registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Definir la situación regulatoria: no hay registro vigente en Colombia, por lo que habría que evaluar un nuevo registro o la reactivación del" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

