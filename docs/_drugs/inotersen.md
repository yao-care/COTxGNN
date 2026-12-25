---
layout: default
title: Inotersen
parent: Solo Predicción del Modelo (L5)
nav_order: 343
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Inotersen: nueva indicación predicha, Porfiria aguda intermitente (nivel de evidencia L5). Indicación original: No especificada en el registro (el texto aprobado solo indica \"INOTER…"
monitor_inn: "inotersen"
predicted_indications: ["acute intermittent porphyria", "appendicitis", "IgG4-related pachymeningitis", "IgG4-related retroperitoneal fibrosis", "non-infectious meningitis", "peritonitis", "infectious meningitis", "IgG4-related mesenteritis", "IgG4-related mediastinitis", "eosinophilic angiocentric fibrosis"]
---

# Inotersen
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Inotersen: De Amiloidosis Hereditaria por Transtiretina (según INVIMA, indicación no detallada) a Porfiria Aguda Intermitente
{: .text-alpha }

## Resumen en Una Frase

Inotersen es un oligonucleótido antisentido que silencia el ARN mensajero de la transtiretina (TTR); en el registro sanitario colombiano solo figura con el nombre del principio activo, sin texto de indicación detallado.
El modelo TxGNN predice que podría ser efectivo para **porfiria aguda intermitente**, pero no existen ensayos clínicos registrados y solo hay **1 publicación** (una revisión general) que toca el tema de forma indirecta.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo indica "INOTERSEN") |
| Nueva Indicación Predicha | Porfiria aguda intermitente |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Inotersen es (traducción no oficial): «Inhibidor antisentido del ARNm de la transtiretina». Texto original en inglés: "Transthyretin mRNA antisense inhibitor" ([ChEMBL CHEMBL4297537 (inotersen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297537), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, inotersen es un oligonucleótido antisentido dirigido al ARNm de la transtiretina (TTR), y su uso establecido es en la neuropatía de la amiloidosis hereditaria por TTR. Esta descripción proviene del análisis de la prediccion y no de una ficha de mecanismo confirmada.

La porfiria aguda intermitente es un trastorno hepático de la biosíntesis del hemo (deficiencia de HMBS) con manifestaciones neuropáticas. El único vínculo identificado es una revisión sobre trastornos neuromusculares genéticos que describe terapias con oligonucleótidos para neuropatías periféricas en general. No se ha establecido una conexión mecanística directa entre el silenciamiento de TTR y el metabolismo de las porfirinas.

El puntaje alto del modelo probablemente refleja la cercanía en la red de conocimiento con otras neuropatías genéticas y con terapias dirigidas al ARN (por ejemplo, givosirán, aprobado para esta enfermedad). Por ello, la predicción debe considerarse una hipótesis computacional y no una señal de eficacia.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [30847674](https://pubmed.ncbi.nlm.nih.gov/30847674/) | 2019 | Revisión | Neurological Sciences | Revisión de terapias nuevas y disponibles para neuropatías periféricas genéticas, incluida la amiloidosis hereditaria por TTR; no aborda directamente la porfiria aguda intermitente |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20206946 | TEGSEDI™ 284 MG/1.5ML | SOLUCION INYECTABLE | INOTERSEN | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-inotersen-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Inotersen los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | PTC THERAPEUTICS COLOMBIA S.A.S | 1 |
| Descripción ATC | INOTERSEN | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-inotersen-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no provienen del prospecto): trombocitopenia y glomerulonefritis.
- **Interacciones farmacológicas**: se identificaron 132 interacciones. Entre las de nivel mayor destacan anfotericina B (incluidas sus formulaciones lipídicas, de sulfato de colesterilo y liposomal), vancomicina, aminoglucósidos (kanamicina, neomicina, estreptomicina), polimixina B, ácido acetilsalicílico, salicilatos y derivados de mesalazina (mesalazina, balsalazida, olsalazina, sulfasalazina) y ácido iotalámico. De nivel moderado: dexfenfluramina, fenfluramina, exenatida, naltrexona y sibutramina.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo y en una revisión general sin relación directa con la porfiria aguda intermitente; no hay ensayos clínicos ni vínculo mecanístico demostrado. Además, los riesgos conocidos (trombocitopenia, glomerulonefritis) son relevantes.

<!-- review:begin co-lic-20261105-inotersen-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y los riesgos conocidos (trombocitopenia, glomerulonefritis) son relevantes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-inotersen-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y del prospecto oficial (advertencias y contraindicaciones), para poder completar el análisis de seguridad
- Evidencia preclínica que relacione el silenciamiento de TTR con la vía del hemo o con la neuropatía porfírica
- Comparación con alternativas ya aprobadas dirigidas al ARN para esta enfermedad

<!-- review:begin co-lic-20261031-inotersen-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Comparación con alternativas ya aprobadas dirigidas al ARN para esta enfermedad / Aclaración del estado regulatorio (registro cancelado) y de la viabilidad de acceso al producto en Colombia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-inotersen-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclaración del estado regulatorio (registro cancelado) y de la viabilidad de acceso al producto en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL4297537 (inotersen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297537) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

