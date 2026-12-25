---
layout: default
title: Tamsulosin
parent: Solo Predicción del Modelo (L5)
nav_order: 605
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Tamsulosin: nueva indicación predicha, Hipertricosis universal congénita tipo Ambras (nivel de evidencia L5). Indicación original: Tamsulosina y dutasterida"
monitor_inn: "tamsulosin"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "migraine with brainstem aura"]
---

# Tamsulosin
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

## Tamsulosina: De Tamsulosina y Dutasterida (Hiperplasia Prostática) a Hipertricosis Universal Congénita tipo Ambras
{: .text-alpha }

## Resumen en Una Frase

Tamsulosina es un antagonista de los receptores adrenérgicos alfa-1, registrado en Colombia en combinación con dutasterida (producto TAMSULON® DUO), cuyo uso habitual es el tratamiento de los síntomas de la hiperplasia prostática benigna.
El modelo TxGNN predice que podría ser efectivo para **hipertricosis universal congénita tipo Ambras**, pero **no existen ensayos clínicos ni publicaciones** que respalden esta dirección: es una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Tamsulosina y dutasterida (según el registro INVIMA; el texto no detalla la enfermedad) |
| Nueva Indicación Predicha | Hipertricosis universal congénita tipo Ambras |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 16 de 20) |
| Número de Registros Sanitarios | 20 (vigentes: 16) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tamsulosin (traducción no oficial): «Los síntomas asociados a la hiperplasia prostática benigna (HPB) están relacionados con la obstrucción del tracto de salida vesical, que consta de dos componentes subyacentes: estático y dinámico. El componente estático está relacionado con un aumento del tamaño de la próstata causado, en parte, por una proliferación de células de músculo liso en el estroma prostático. […] La tamsulosina, un agente bloqueante de los adrenorreceptores alfa 1, presenta selectividad por los receptores alfa 1 de la próstata humana.» Texto original en inglés: "The symptoms associated with benign prostatic hyperplasia (BPH) are related to bladder outlet obstruction, which is comprised of two underlying components: static and dynamic. The static component is related to an increase in prostate size caused, in part, by a proliferation of smooth muscle cells in the prostatic stroma. […] Tamsulosin, an alpha 1 adrenoceptor blocking agent, exhibits selectivity for alpha 1 receptors in the human prostate." ([DailyMed: tamsulosin hydrochloride prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6b6aeab-bedd-4254-8811-4f65cf8a351f), versión del 2026-11-12; consultado el 2026-11-19). Según el conocimiento farmacológico general, la tamsulosina bloquea los receptores adrenérgicos alfa-1A/1D del músculo liso de la próstata y el cuello vesical, lo que mejora el flujo urinario. Es un tratamiento sintomático, sin efecto conocido sobre el folículo piloso.

Con los datos compilados, **no se identifica un vínculo mecanístico creíble**. El síndrome de Ambras es un trastorno genético raro (reordenamientos cromosómicos que afectan la regulación de TRPS1) y no hay evidencia de que el bloqueo alfa-1 influya en el crecimiento del cabello o del vello. El puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas con el pelo, no evidencia biológica ni una base farmacológica.

Otras predicciones del modelo (hipertricosis, hipotricosis, alopecia areata difusa, alopecia, malformaciones congénitas y migraña con aura de tronco encefálico) tienen igualmente nivel L5 y ningún mecanismo plausible. Para la migraña, los efectos vasodilatadores y ortostáticos de la tamsulosina podrían incluso empeorar la cefalea o el mareo.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal (Ambras). Para la predicción de alopecia (posición 9) se recuperaron dos artículos, que **no constituyen evidencia de beneficio** y reflejan probablemente el contexto de coprescripción en hiperplasia prostática:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33175100](https://pubmed.ncbi.nlm.nih.gov/33175100/) | 2021 | Cohorte / farmacovigilancia | JAMA Dermatology | Suicidalidad y eventos adversos psicológicos con finasterida (alopecia e HPB); no evalúa tamsulosina |
| [32826647](https://pubmed.ncbi.nlm.nih.gov/32826647/) | 2021 | Estudio transversal / cohorte | Cornea | Cambios morfológicos de las glándulas de Meibomio en hombres con HPB; no evalúa tamsulosina para pérdida de cabello |

---

<!-- review:begin co-lt-20261225-tamsulosin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Tamsulosin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00457457](https://clinicaltrials.gov/study/NCT00457457) | Study the Effects of Different Doses of UK-369,003 in Men With Lower Urinary Tract Symptoms. | Phase 2 | Completed | 609 | Pfizer Investigational Site | 2007-05 – 2008-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-tamsulosin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19901908 | TAMSULON® 0.4 MG | CAPSULA DE LIBERACION PROLONGADA | TAMSULOSINA | Vigente |
| 19995226 | OMNIC OCAS® COMPRIMIDOS RECUBIERTOS DE LIBERACION PROLONGADA | TABLETA DE LIBERACION PROLONGADA | TAMSULOSINA | Vigente |
| 20011017 | DEMULIN® ER 0.4 | CAPSULA DE LIBERACION PROLONGADA | TAMSULOSINA | Vigente |
| 20020466 | DUODART® CAPSULAS | CAPSULA DURA | TAMSULOSINA Y DUTASTERIDA | Vigente |
| 20064702 | TAMSECOX 0.4 MG CAPSULA DE LIBERACIÓN MODIFICADA | CAPSULA DE LIBERACION PROLONGADA | TAMSULOSINA | Vigente |

Se muestran 5 de 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-tamsulosin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tamsulosin los datos contienen 20 registro(s): 16 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DE LIBERACION PROLONGADA | 6 |
| Forma farmacéutica | CAPSULA DURA | 6 |
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 1 |
| Forma farmacéutica | COMPRIMIDO | 1 |
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Forma farmacéutica | TABLETA DE LIBERACIÓN MODIFICADA | 1 |
| Titular del registro | ASTELLAS PHARMA US. INC. | 2 |
| Titular del registro | SANDOZ GMBH | 2 |
| Titular del registro | MONTE VERDE S.A. | 1 |
| Titular del registro | LABORATORIOS LEGRAND S.A. | 1 |
| Titular del registro | GLAXOSMITHKLINE COLOMBIA S.A. | 1 |
| Titular del registro | NOVAMED S.A.S. | 1 |
| Titular del registro | otros 8 valor(es) | 8 |
| Descripción ATC | TAMSULOSINA Y DUTASTERIDA | 7 |
| Descripción ATC | TAMSULOSINA | 6 |
| Descripción ATC | TAMSULOSINA Y SOLIFENACINA | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 16 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tamsulosin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** atrofia multisistémica, síndrome de taquicardia postural ortostática, hipotensión ortostática, enfermedad hepática, enfermedad de la vesícula biliar, priapismo y síndrome del iris flácido intraoperatorio.
- **Interacciones farmacológicas:** se identificaron 202 interacciones. Entre las principales:
  - **Mayor:** claritromicina.
  - **Moderadas:** bupropión, aprepitant, morfina, lorcaserina, canagliflozina, cimetidina, dapagliflozina, dronabinol, clotrimazol, dexfenfluramina, eliglustat, empagliflozina, ertugliflozina, fenfluramina, fenilbutirato de glicerol, miconazol, nabilona y opio.

Las advertencias y contraindicaciones del prospecto de INVIMA no están disponibles; consultar el prospecto para esa información.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo (nivel L5), sin ensayos, sin literatura de respaldo y sin mecanismo plausible.

<!-- review:begin co-lic-20261105-tamsulosin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa únicamente en el puntaje del modelo (nivel L5), sin ensayos, sin literatura de respaldo y sin mecanismo plausible. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tamsulosin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank) y un análisis que justifique algún vínculo con la biología del folículo piloso o con TRPS1.
- Advertencias y contraindicaciones del prospecto de INVIMA para completar el tamizaje de seguridad.
- Evidencia preclínica o de series de casos que respalde algún efecto sobre el crecimiento del pelo.
- Considerar priorizar otras predicciones o fármacos con mayor plausibilidad biológica.

<!-- review:begin co-lic-20261105-tamsulosin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar si, dado el estado cancelado del registro, existe una presentación vigente de tamsulosina en monoterapia en Colombia. / Considerar priorizar otras predicciones o fármacos con mayor plausibilidad biológica." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tamsulosin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Evaluar si, dado el estado cancelado del registro, existe una presentación vigente de tamsulosina en monoterapia en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: tamsulosin hydrochloride prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6b6aeab-bedd-4254-8811-4f65cf8a351f) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 16 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

