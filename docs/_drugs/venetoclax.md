---
layout: default
title: Venetoclax
parent: Solo Predicción del Modelo (L5)
nav_order: 656
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Venetoclax: nueva indicación predicha, Linfoma de Hodgkin (nivel de evidencia L5). Indicación original: No especificada en el registro (el texto apr…"
monitor_inn: "VENETOCLAX"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
---

# Venetoclax
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Venetoclax: De Indicación No Especificada en el Registro a Linfoma de Hodgkin
{: .text-alpha }

## Resumen en Una Frase

Venetoclax es un inhibidor oral de BCL-2. Su registro sanitario en Colombia solo consigna el nombre del principio activo y no detalla la indicación aprobada. El modelo TxGNN predice que podría ser efectivo en **leucemia linfocítica crónica/linfoma linfocítico de células pequeñas (LLC/LLCP) del subtipo de centro pregerminal**, pero solo hay **0 ensayos clínicos** y **1 publicación** indirecta que respalden esta predicción. Además, este subtipo pertenece a una indicación ya establecida de venetoclax, por lo que no es un reposicionamiento genuino.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo repite el nombre "Venetoclax") |
| Nueva Indicación Predicha | Leucemia linfocítica crónica/linfoma linfocítico de células pequeñas del centro pregerminal (LLC/LLCP con IGHV no mutado) |
| Puntaje de Prediccion TxGNN | 0.9951 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Venetoclax (traducción no oficial): «El venetoclax es un inhibidor de molécula pequeña, selectivo y con biodisponibilidad oral, de BCL-2, una proteína antiapoptótica. Se ha demostrado la sobreexpresión de BCL-2 en células de LLC y LMA, donde media la supervivencia de las células tumorales y se ha asociado con resistencia a los quimioterápicos.» Texto original en inglés: "Venetoclax is a selective and orally bioavailable small-molecule inhibitor of BCL-2, an anti-apoptotic protein. Overexpression of BCL-2 has been demonstrated in CLL and AML cells where it mediates tumor cell survival and has been associated with resistance to chemotherapeutics." ([DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018), versión del 2026-05-20; consultado el 2026-11-19). Venetoclax se conoce como un inhibidor selectivo de la proteína antiapoptótica BCL-2. Al bloquearla, restablece la muerte celular programada en células malignas que dependen de BCL-2 para sobrevivir.

La LLC/LLCP es una neoplasia de linfocitos B con marcada dependencia de BCL-2, por lo que el encaje mecanístico es fuerte. El subtipo predicho corresponde a la LLC con genes IGHV no mutados, de origen pregerminal y pronóstico desfavorable. Según el análisis de los datos, este subtipo forma parte de una indicación ya establecida de venetoclax (LLC/LLCP). Por eso la predicción es biológicamente plausible, pero más una confirmación que un hallazgo nuevo.

La única publicación vinculada es una revisión sobre la estructura y función del receptor de células B (BCR) tumoral en la LLC. Aporta contexto biológico sobre este subtipo, pero no evalúa venetoclax directamente. Por ello la evidencia es indirecta.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para este subtipo específico.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35158929](https://pubmed.ncbi.nlm.nih.gov/35158929/) | 2022 | Revisión / análisis traslacional | Cancers | Analiza la estructura y función del receptor de células B tumoral en la LLC. Distingue la LLC con IGHV no mutado (origen pregerminal, mal pronóstico) de la mutada (origen postgerminal, buen pronóstico). Es evidencia indirecta sobre biología, no sobre venetoclax. |

---

<!-- review:begin co-lt-20261225-venetoclax-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Venetoclax como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05947851](https://clinicaltrials.gov/study/NCT05947851) | A Study of Nemtabrutinib Plus Venetoclax vs Venetoclax + Rituximab (VR) in Second-line (2L) + Relapsed/Refractory (R/R) Chronic Lymphocytic Leukemia/S… | Phase 3 | Recruiting | 735 | Fundacion Colombiana de Cancerología Clinica Vida ( Site 1707) · Fundación Valle del Lili ( Site 1703) | 2023-08-08 – 2035-07-01 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-venetoclax-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20139971 | VENCLEXTA® 100 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | VENETOCLAX | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lic-20261201s-venetoclax-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Venetoclax está comercializado en Colombia y tiene 1 registro vigente de 1 en total." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-venetoclax-1 -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de BCL-2, mimético de BH3) |
| Riesgo de Mielosupresión | Medio a alto. La literatura describe citopenias (neutropenia, trombocitopenia) como eventos frecuentes |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función renal y hepática, electrolitos, ácido úrico y fósforo (riesgo de síndrome de lisis tumoral) |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-venetoclax-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Venetoclax los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | ABBVIE S.A.S. | 1 |
| Descripción ATC | VENETOCLAX | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-venetoclax-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** la consulta de interacciones se completó y arrojó 100 interacciones. Entre las 20 listadas, las de nivel **mayor** son:
  - Aprepitant
  - Dexametasona
  - Claritromicina
  - Eliglustat
  - Rolapitant
  - Fidaxomicina
  - Cobicistat
  - Deferiprona
  - Samario (153Sm) lexidronam

  Las de nivel **moderado** incluyen:
  - Alvimopán
  - Loperamida
  - Cimetidina
  - Naldemedina
  - Metreleptina
  - Miconazol
  - Rifaximina
  - Clotrimazol
  - Troglitazona
  - Deferasirox

  La de nivel **menor** es naloxegol.
- Venetoclax es sustrato de CYP3A. Los inhibidores de esta enzima, como los azoles (p. ej., posaconazol) y los macrólidos, pueden requerir ajuste de dosis.
- Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
En Colombia, venetoclax figura en los datos del INVIMA (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia).

<!-- review:begin co-lic-20261201s-venetoclax-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "En Colombia, venetoclax está comercializado y tiene 1 registro vigente de 1 en total." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-venetoclax-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias, contraindicaciones e indicaciones aprobadas) para completar la evaluación de seguridad.
- Obtener datos detallados del mecanismo de acción desde DrugBank.
- Aclarar la situación regulatoria: el texto de indicación no detalla el uso aprobado.
- Reorientar el análisis hacia candidatos con evidencia clínica específica, como linfoma folicular (L2) o leucemia mieloide crónica BCR-ABL1 positiva (L2). La leucemia mieloide (L1) ya es un uso clínico establecido.
- Diseñar un plan de monitoreo para síndrome de lisis tumoral, citopenias e interacciones con inhibidores de CYP3A.

<!-- review:begin co-lic-20261105-venetoclax-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria: el registro está cancelado y el texto de indicación no detalla el uso aprobado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-venetoclax-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el registro está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) |
| 2026-12-01 | „comercializado, 1 registro vigente de 1“ → eliminado | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „comercializado, 1 registro vigente de 1“ → figura en los datos del INVIMA (ver Resumen rápido y tabla) | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

