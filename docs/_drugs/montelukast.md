---
layout: default
title: Montelukast
parent: Evidencia Alta (L1-L2)
nav_order: 454
evidence_level: L2
indication_count: 2
last_modified_at: 2026-11-24
description: "Montelukast: nueva indicación predicha, Bronquitis (nivel de evidencia L2). Indicación original: No especificada en el registro (el texto aprobado solo dice \"MONTELUK…"
monitor_inn: "MONTELUKAST"
predicted_indications: ["bronchitis", "atopic eczema"]
---

# Montelukast
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **2** 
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

## Montelukast: De Indicación No Detallada en el Registro a Bronquitis
{: .text-alpha }

## Resumen en Una Frase

Montelukast es un antagonista del receptor de cisteinil-leucotrienos (CysLT1). El modelo TxGNN predice que podría ser efectivo para **bronquitis**, con **17 ensayos clínicos** y **20 publicaciones** relacionados. Sin embargo, buena parte de esa evidencia se refiere a bronquiolitis y bronquiolitis obliterante, no a bronquitis en sentido estricto.

<!-- review:begin co-lic-20261031-montelukast-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "En Colombia solo figura un registro sanitario, hoy cancelado, cuyo texto de indicación se limita al nombre del fármaco. El modelo TxGNN predice que podría ser efectivo para **bronquitis**, con **17 ensayos clínicos** y **20 publicaciones** relacionados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-montelukast-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo dice "MONTELUKAST"). La literatura lo describe como fármaco para asma y rinitis alérgica |
| Nueva Indicación Predicha | Bronquitis |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L2 (un ensayo de Fase 3 completado; no hay dos ECA de Fase 3 completados) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Montelukast (traducción no oficial): «Los cisteinil leucotrienos (LTC 4, LTD 4, LTE 4 ) son productos del metabolismo del ácido araquidónico y se liberan desde diversas células, incluidos los mastocitos y los eosinófilos. Estos eicosanoides se unen a los receptores de cisteinil leucotrienos (CysLT). […] El montelukast es un compuesto activo por vía oral que se une con alta afinidad y selectividad al receptor CysLT 1 (con preferencia frente a otros receptores de las vías respiratorias farmacológicamente importantes, como el receptor prostanoide, colinérgico o β-adrenérgico).» Texto original en inglés: "The cysteinyl leukotrienes (LTC 4, LTD 4, LTE 4 ) are products of arachidonic acid metabolism and are released from various cells, including mast cells and eosinophils. These eicosanoids bind to cysteinyl leukotriene (CysLT) receptors. […] Montelukast is an orally active compound that binds with high affinity and selectivity to the CysLT 1 receptor (in preference to other pharmacologically important airway receptors, such as the prostanoid, cholinergic, or β-adrenergic receptor)." ([DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842), versión del 2025-04-30; consultado el 2026-11-19). Según la literatura revisada, montelukast es un antagonista selectivo del receptor CysLT1. Bloquea los efectos de los leucotrienos, mediadores inflamatorios que provocan broncoconstricción, aumento de la secreción de moco y reclutamiento de eosinófilos.

La relación con la bronquitis es plausible. Los leucotrienos participan en la inflamación de la vía aérea inferior. Varios estudios exploran montelukast en cuadros cercanos: bronquiolitis viral en lactantes, bronquitis obstructiva recurrente en niños, bronquitis eosinofílica no asmática y bronquiolitis obliterante tras trasplante. La literatura señala que los leucotrienos cisteinílicos se liberan durante la infección por virus respiratorio sincitial (VRS), lo que respalda la hipótesis.

El puntaje del modelo debe leerse con cautela. La mayoría de los ensayos son sobre bronquiolitis, un cuadro distinto de la bronquitis. Además, la relevancia de los ensayos para esta indicación aún no ha sido evaluada.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00076973](https://clinicaltrials.gov/study/NCT00076973) | Fase 3 | Completado | 1125 | Dos dosis de montelukast (MK0476) vs. placebo para síntomas respiratorios de bronquiolitis por VRS en niños de 3 a 24 meses |
| [NCT00863317](https://clinicaltrials.gov/study/NCT00863317) | N/A | Completado | 141 | Montelukast diario vs. placebo, doble ciego, sobre la duración de la enfermedad aguda en lactantes con primera bronquiolitis |
| [NCT01370187](https://clinicaltrials.gov/study/NCT01370187) | N/A | Completado | 146 | Montelukast en bronquiolitis aguda y sibilancias posbronquiolitis en lactantes de 3 a 12 meses |
| [NCT00524693](https://clinicaltrials.gov/study/NCT00524693) | N/A | Completado | 51 | Montelukast vs. placebo en bronquiolitis aguda por VRS: evolución clínica y perfil de citoquinas |
| [NCT04613180](https://clinicaltrials.gov/study/NCT04613180) | Fase 4 | Desconocido | 100 | Eficacia de montelukast para tratar y prevenir la bronquitis obstructiva recurrente en niños de 1 a 7 años |
| [NCT01121016](https://clinicaltrials.gov/study/NCT01121016) | Fase 4 | Desconocido | 63 | Montelukast añadido a budesonida inhalada en bronquitis eosinofílica no asmática (tos crónica/subaguda), doble ciego |
| [NCT00394160](https://clinicaltrials.gov/study/NCT00394160) | Fase 2 | Completado | 12 | Seguridad y perfil plasmático de montelukast en gránulos en lactantes de 1 a 3 meses con bronquiolitis |
| [NCT00656058](https://clinicaltrials.gov/study/NCT00656058) | Fase 2 | Completado | 25 | Montelukast para bronquiolitis obliterante tras trasplante de progenitores hematopoyéticos, en niños y adultos |
| [NCT01307462](https://clinicaltrials.gov/study/NCT01307462) | Fase 2 | Completado | 36 | Combinación fluticasona, azitromicina y montelukast en bronquiolitis obliterante tras trasplante de células madre |
| [NCT01211509](https://clinicaltrials.gov/study/NCT01211509) | Fase 4 | Completado | 30 | Montelukast vs. placebo para frenar el síndrome de bronquiolitis obliterante tras trasplante pulmonar |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [25773054](https://pubmed.ncbi.nlm.nih.gov/25773054/) | 2015 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Evalúa los inhibidores de leucotrienos, como montelukast, en bronquiolitis de lactantes y niños pequeños |
| [24118637](https://pubmed.ncbi.nlm.nih.gov/24118637/) | 2014 | Revisión sistemática | Pediatr Allergy Immunol | Eficacia de montelukast para prevenir sibilancias tras bronquiolitis por VRS |
| [25563311](https://pubmed.ncbi.nlm.nih.gov/25563311/) | 2015 | Estudio clínico | Chin Med J | Montelukast añadido a budesonida en bronquitis eosinofílica no asmática: efecto sobre inflamación de la vía aérea, tos y calidad de vida |
| [29704475](https://pubmed.ncbi.nlm.nih.gov/29704475/) | 2018 | Guía/Panel de expertos | Chest | Revisiones sistemáticas sobre tratamientos de la tos crónica posterior a bronquiolitis viral aguda en niños |
| [38504551](https://pubmed.ncbi.nlm.nih.gov/38504551/) | 2024 | Revisión | Ther Adv Respir Dis | Potencial terapéutico y posibles mecanismos de montelukast en bronquiolitis obliterante tras trasplante pulmonar y de progenitores hematopoyéticos |
| [38485149](https://pubmed.ncbi.nlm.nih.gov/38485149/) | 2024 | Guía de práctica clínica | Eur Respir J | Guías ERS/EBMT para el tratamiento de la enfermedad de injerto contra huésped crónica pulmonar en adultos |
| [40926299](https://pubmed.ncbi.nlm.nih.gov/40926299/) | 2025 | Consenso | Br J Haematol | Consenso de Taiwán sobre diagnóstico, vigilancia y manejo de la enfermedad de injerto contra huésped crónica pulmonar |
| [30038355](https://pubmed.ncbi.nlm.nih.gov/30038355/) | 2019 | Revisión | Bone Marrow Transplant | Retos diagnósticos y terapéuticos del síndrome de bronquiolitis obliterante |
| [28545478](https://pubmed.ncbi.nlm.nih.gov/28545478/) | 2017 | Preclínico (ratas) | J Cardiothorac Surg | Papel de LTB4 y montelukast en la bronquiolitis obliterante asociada a trasplante |
| [14766663](https://pubmed.ncbi.nlm.nih.gov/14766663/) | 2004 | Comentario | Am J Respir Crit Care Med | Comentario sobre montelukast en bronquiolitis por VRS |

---

<!-- review:begin co-lt-20261225-montelukast-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Montelukast como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00328718](https://clinicaltrials.gov/study/NCT00328718) | Pediatric ADVAIR DISKUS Versus Oral Montelukast Chewable Tablets | Phase 3 | Completed | 526 | GSK Investigational Site | 2005-10 – 2007-04 |
| [NCT01437735](https://clinicaltrials.gov/study/NCT01437735) | Dose Finding Study for QAW039 in Asthma | Phase 2 | Completed | 1043 | Novartis Investigative Site | 2011-08 – 2013-11 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-montelukast-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19935334 | CERROKAST® 5 MG TABLETAS MASTICABLES | TABLETA MASTICABLE | MONTELUKAST | Vigente |
| 19936346 | MONTELUKAST 4 MG TABLETA MASTICABLE | TABLETA MASTICABLE | MONTELUKAST | Vigente |
| 19939789 | MONTELUKAST 10 MG TABLETA CUBIERTA | TABLETA CUBIERTA CON PELICULA | MONTELUKAST | Vigente |
| 19961834 | ASMONT® 5 MG TABLETAS MASTICABLES | TABLETA MASTICABLE | MONTELUKAST | Vigente |
| 19961836 | ASMONT ® 4 MG TABLETAS MASTICABLES | TABLETA MASTICABLE | MONTELUKAST | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261105-montelukast-2 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Fabricante: TECNOFAR TQ S.A.S. No hay registros vigentes para este fármaco." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. También se eliminó la línea «Fabricante: TECNOFAR TQ S.A.S.», que describía solo el registro de la tabla anterior; los registros actuales tienen distintos titulares (tabla de Información de Mercado en Colombia). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-montelukast-2 -->

---

<!-- review:begin co-lf-20261225-montelukast-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Montelukast los datos contienen 20 registro(s): 18 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA MASTICABLE | 13 |
| Forma farmacéutica | TABLETA RECUBIERTA | 2 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Forma farmacéutica | TABLETA | 1 |
| Forma farmacéutica | GRANULOS | 1 |
| Titular del registro | PATMAR S.A. | 3 |
| Titular del registro | TECNOQUIMICAS S.A. | 3 |
| Titular del registro | LABORATORIOS BUSSIÉ S.A. | 2 |
| Titular del registro | MSN LABORATORIES PRIVATE LIMITED | 2 |
| Titular del registro | GRUPO UNIPHARM S.A. Y/O LABORATORIOS UNI S.A. | 2 |
| Titular del registro | LABORATORIOS LA SANTÉ S.A. | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | MONTELUKAST | 18 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 18 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-montelukast-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: se identificaron 100 interacciones. Las de nivel moderado incluyen dexametasona, metronidazol, miconazol, nateglinida, nitisinona y troglitazona. Otras interacciones listadas tienen nivel sin clasificar, entre ellas calcitriol, fentermina, pantoprazol, glimepirida, mesalazina, doxiciclina, clotrimazol, acarbosa, morfina, metformina, omeprazol, rosiglitazona, lansoprazol y sucralfato.
- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento del modelo asocia el fármaco con trastorno de ansiedad, trastorno neurótico, trastorno distímico, ansiedad, síndrome hipereosinofílico y vasculitis cutánea. Esto debe verificarse con fuentes clínicas.
- **Señal neuropsiquiátrica**: la literatura incluida señala que la FDA emitió en 2020 una advertencia en recuadro negro por eventos neuropsiquiátricos. Los estudios de cohorte y las revisiones sistemáticas citados en los datos compilados examinan este riesgo, también en niños.

Consultar el prospecto para las advertencias y contraindicaciones oficiales, que no están disponibles en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Existe un ensayo de Fase 3 completado con gran muestra (n=1125), pero evalúa bronquiolitis por VRS en lactantes, no bronquitis, y los datos disponibles no muestran sus resultados. El resto son estudios pequeños de Fase 2 o 4 y revisiones, con relevancia aún por evaluar. Además, no se pudo revisar la información de seguridad del prospecto, lo cual impide avanzar al tamizaje de seguridad.

<!-- review:begin co-lic-20261105-montelukast-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registro sanitario vigente en Colombia y no se pudo revisar la información de seguridad del prospecto, lo cual impide avanzar al tamizaje de seguridad." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-montelukast-3 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del registro en INVIMA (advertencias y contraindicaciones oficiales).
- Obtener los datos del mecanismo de acción desde DrugBank.
- Definir con precisión la indicación objetivo (bronquitis aguda, bronquitis obstructiva recurrente en niños, bronquitis eosinofílica o bronquiolitis) y revisar los resultados publicados de NCT00076973 y de la revisión Cochrane de 2015.
- Evaluar la relevancia de cada ensayo y publicación para la indicación elegida.
- Elaborar un plan de monitoreo neuropsiquiátrico, sobre todo si la población objetivo son niños.
- Como referencia, en los datos compilados otras predicciones tienen mayor respaldo: asma (L1, Proceed with Guardrails) y eccema atópico (L1, Research Question).

<!-- review:begin co-lic-20261105-montelukast-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria: no hay registro vigente en Colombia. / Como referencia, en los datos compilados otras predicciones tienen mayor respaldo: asma (L1, Proceed with Guardrails) y eccema atópico (L1, Research Question)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-montelukast-4 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "En Colombia solo figura un registro sanitario, hoy cancelado, cuyo texto de indicación se limita al nombre del fármaco" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Eliminado: "No hay registros vigentes para este fármaco" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay registro sanitario vigente en Colombia y" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la situación regulatoria: no hay registro vigente en Colombia" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 18 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

