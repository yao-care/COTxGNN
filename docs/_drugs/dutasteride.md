---
layout: default
title: Dutasteride
parent: Solo Predicción del Modelo (L5)
nav_order: 243
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Dutasteride: nueva indicación predicha, Hipertricosis universal congénita tipo Ambras (nivel de evidencia L5). Indicación original: Dutasterida"
monitor_inn: "DUTASTERIDE"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "familial isolated trichomegaly"]
---

# Dutasteride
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

## Dutasterida: De Dutasterida (indicación registrada sin detalle) a Hipertricosis Universal Congénita tipo Ambras
{: .text-alpha }

## Resumen en Una Frase

Dutasterida es un inhibidor de la 5-alfa-reductasa, registrado en Colombia como dutasterida sola y en combinación con tamsulosina; el texto de indicación del registro no detalla la enfermedad tratada.
El modelo TxGNN predice que podría ser efectivo para **hipertricosis universal congénita tipo Ambras**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta predicción.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Dutasterida (el registro sanitario no detalla la enfermedad) |
| Nueva Indicación Predicha | Hipertricosis universal congénita tipo Ambras |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 15 de 17) |
| Número de Registros Sanitarios | 17 (vigentes: 15) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dutasteride (traducción no oficial): «La dutasterida inhibe la conversión de testosterona en DHT. La DHT es el andrógeno principalmente responsable del desarrollo inicial y del posterior agrandamiento de la glándula prostática. La testosterona se convierte en DHT por acción de la enzima 5 alfa-reductasa, que existe en 2 isoformas, tipo 1 y tipo 2.» Texto original en inglés: "Dutasteride inhibits the conversion of testosterone to DHT. DHT is the androgen primarily responsible for the initial development and subsequent enlargement of the prostate gland. Testosterone is converted to DHT by the enzyme 5 alpha-reductase, which exists as 2 isoforms, type 1 and type 2." ([DailyMed: dutasteride prescribing information, Strides Pharma Science Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c78d18cf-05df-4154-b2f9-39cc374ca9e3), versión del 2026-08-27; consultado el 2026-11-19). Según la información conocida, la dutasterida inhibe la 5-alfa-reductasa tipo 1 y tipo 2, con lo que reduce la dihidrotestosterona (DHT). Su eficacia está establecida en afecciones dependientes de andrógenos, como la hiperplasia prostática benigna y la alopecia androgenética.

El síndrome de Ambras es un trastorno congénito del crecimiento del cabello con base genética (reordenamientos cromosómicos que afectan la regulación de TRPS1). No se sabe que la hipertricosis de esta condición dependa de andrógenos, por lo que el vínculo mecanístico es **especulativo**.

La puntuación del modelo TxGNN (aprendizaje profundo) es muy alta, pero es solo una predicción, sin ensayos ni literatura que la respalden. Las demás predicciones del modelo (hipertricosis, anomalías del tallo piloso, hipotricosis, etc.) tienen el mismo problema: la puntuación proviene del modelo TxGNN y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas (fenotipos de pelo y ectodermo), no evidencia biológica ni una razón farmacológica. En la hipertricosis, además, la dirección del efecto es ambigua, porque los inhibidores de la 5-alfa-reductasa se usan sobre todo para reducir efectos androgénicos en el cabello.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal (Ambras).

Como referencia, la octava predicción (alopecia areata difusa) tiene una única publicación, que corresponde a otra enfermedad y aporta solo contexto indirecto:

<!-- review:begin co-lic-20261105-dutasteride-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los tres registros están cancelados; no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dutasteride-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41714473](https://pubmed.ncbi.nlm.nih.gov/41714473/) | 2026 | Revisión | American Journal of Clinical Dermatology | Revisión narrativa sobre fisiopatología, evaluación clínica y tratamientos de la alopecia androgenética en mujeres; no evalúa la alopecia areata |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19937616 | AVODART®0.5 MG | CAPSULA BLANDA | DUTASTERIDA | Vigente |
| 20020466 | DUODART® CAPSULAS | CAPSULA DURA | TAMSULOSINA Y DUTASTERIDA | Vigente |
| 20115124 | TAMSULON® DUO | CAPSULA DURA | TAMSULOSINA Y DUTASTERIDA | Vigente |
| 20128081 | DUTASVITAE® 0.5 MG CÁPSULAS BLANDAS | CAPSULA BLANDA | DUTASTERIDA | Vigente |
| 20129379 | DUTAZ® 0.5 MG | CAPSULA BLANDA | DUTASTERIDA | Vigente |

Se muestran 5 de 17 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-dutasteride-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dutasteride los datos contienen 17 registro(s): 15 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA BLANDA | 7 |
| Forma farmacéutica | CAPSULA DURA | 7 |
| Forma farmacéutica | CAPSULA DE LIBERACION PROLONGADA | 1 |
| Titular del registro | GALENICUM HEALTH COLOMBIA S.A.S. | 2 |
| Titular del registro | LABORATORIOS LEGRAND S.A. | 2 |
| Titular del registro | GLAXOSMITHKLINE COLOMBIA S.A | 1 |
| Titular del registro | GLAXOSMITHKLINE COLOMBIA S.A. | 1 |
| Titular del registro | ASOFARMA S.A.I. Y C. | 1 |
| Titular del registro | CIPLA LTD | 1 |
| Titular del registro | otros 7 valor(es) | 7 |
| Descripción ATC | TAMSULOSINA Y DUTASTERIDA | 8 |
| Descripción ATC | DUTASTERIDA | 7 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dutasteride-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: atrofia multisistémica, síndrome de taquicardia postural ortostática, hipotensión ortostática, enfermedad hepática, enfermedad de la vesícula biliar, priapismo y síndrome del iris flácido intraoperatorio. Varias de estas parecen asociarse sobre todo al componente tamsulosina de la combinación.
- **Interacciones farmacológicas**: se identificaron 100 interacciones. Las de nivel moderado son aprepitant, cimetidina, claritromicina, clotrimazol y miconazol. Otras (calcitriol, pantoprazol, glimepirida, mesalazina, doxiciclina, morfina, metformina, omeprazol, rosiglitazona, lansoprazol, lactulosa, triamcinolona, prednisona, simvastatina, hidrocortisona) tienen nivel no clasificado.
- **Embarazo**: según el análisis de la predicción, la dutasterida está contraindicada en el embarazo por su efecto sobre el desarrollo genital del feto masculino.

Consultar el prospecto para el resto de la información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni literatura, con un vínculo mecanístico débil.

<!-- review:begin co-lic-20261105-dutasteride-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el modelo (nivel L5), sin ensayos ni literatura, con un vínculo mecanístico débil y sin registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dutasteride-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consultar DrugBank) y análisis de si existe un vínculo real entre la DHT y la hipertricosis de Ambras
- Revisión bibliográfica dirigida y evidencia preclínica que respalde la hipótesis
- Prospecto de INVIMA con advertencias y contraindicaciones para completar el análisis de seguridad
- Evaluar la situación regulatoria: el medicamento está comercializado y cuenta con licencias vigentes
- Priorizar otras predicciones con mayor plausibilidad, como la hipotricosis simple del cuero cabelludo, que tiene cercanía fenotípica con la alopecia androgenética

<!-- review:begin co-lic-20261112-dutasteride-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "con 3 licencias vigentes" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-dutasteride-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los tres registros están cancelados; no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y sin registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: dutasteride prescribing information, Strides Pharma Science Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c78d18cf-05df-4154-b2f9-39cc374ca9e3) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

