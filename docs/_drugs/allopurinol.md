---
layout: default
title: Allopurinol
parent: Solo Predicción del Modelo (L5)
nav_order: 38
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Allopurinol: nueva indicación predicha, Porfiria hepática (nivel de evidencia L5). Indicación original: Alopurinol"
monitor_inn: "Allopurinol"
predicted_indications: ["hepatic porphyria", "idiopathic copper-associated cirrhosis", "hepatoportal sclerosis", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "hepatopulmonary syndrome", "disorder of phenylalanine metabolism", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "idiopathic eosinophilic myositis"]
---

# Allopurinol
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

## Alopurinol: De Alopurinol (indicación registrada sin detalle) a Porfiria Hepática
{: .text-alpha }

## Resumen en Una Frase

Alopurinol es un inhibidor de la xantina oxidasa que se usa principalmente para la hiperuricemia y la gota crónica; en los registros sanitarios de Colombia solo figura con el texto "alopurinol", sin una indicación detallada.
El modelo TxGNN predice que podría ser efectivo para **porfiria hepática**, pero no hay ensayos clínicos y solo **2 publicaciones** de relevancia indirecta (una hipótesis y un estudio preclínico en ratas sobre otro fármaco).
La predicción es, por ahora, una señal del modelo sin respaldo clínico.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Alopurinol (el registro no detalla la indicación; el uso conocido es hiperuricemia y gota crónica) |
| Nueva Indicación Predicha | Porfiria hepática |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 9 de 12) |
| Número de Registros Sanitarios | 12 (vigentes: 9) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Allopurinol (traducción no oficial): «El alopurinol es un análogo estructural de la base púrica natural hipoxantina. El alopurinol y su metabolito oxipurinol inhiben la xantina oxidasa, la enzima responsable de la conversión de hipoxantina en xantina y de xantina en ácido úrico, el producto final del metabolismo de las purinas en los seres humanos.» Texto original en inglés: "Allopurinol is a structural analogue of the natural purine base, hypoxanthine. Allopurinol and its oxypurinol metabolite inhibitor xanthine oxidase, the enzyme responsible for the conversion of hypoxanthine to xanthine and of xanthine to uric acid, the end product of purine metabolism in humans." ([DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449), versión del 2022-02-18; consultado el 2026-11-19). Según la información conocida, el alopurinol inhibe la xantina deshidrogenasa/oxidasa (gen XDH), la enzima que produce ácido úrico, y su eficacia en hiperuricemia y gota crónica está comprobada.

El vínculo con la porfiria hepática es **indirecto y especulativo**. Un artículo de hipótesis de 2019 (PMID 31443750) propone actuar sobre la 5-aminolevulinato sintasa (ALAS1), enzima limitante de la síntesis del hemo, mediante triptófano e inhibidores del uso de hemo por la triptófano 2,3-dioxigenasa. El alopurinol no es un modulador establecido de ALAS1. El segundo artículo (PMID 1567472) trata sobre carbamazepina en hígado de rata, no sobre alopurinol.

Además, hay literatura antigua que sugiere que el alopurinol podría ser porfirinogénico o afectar el hemo oxigenasa y el citocromo P450 en modelos animales, lo que plantea una posible preocupación de seguridad en esta enfermedad. El puntaje alto de TxGNN refleja una predicción de red, no evidencia clínica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31443750](https://pubmed.ncbi.nlm.nih.gov/31443750/) | 2019 | Revisión/Hipótesis | Medical Hypotheses | Propone reducir la actividad de ALAS1 hepática con triptófano o inhibiendo el uso de hemo por la triptófano 2,3-dioxigenasa como terapia de porfirias hepáticas agudas. No evalúa alopurinol. |
| [1567472](https://pubmed.ncbi.nlm.nih.gov/1567472/) | 1992 | Preclínico (rata) | Biochemical Pharmacology | La carbamazepina a dosis muy bajas agrava el metabolismo del hemo en hígado de rata y se comporta como exacerbante de porfirias. No involucra alopurinol. |

---

<!-- review:begin co-lt-20261225-allopurinol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Allopurinol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05586971](https://clinicaltrials.gov/study/NCT05586971) | Tigulixostat, Phase 3 Study, Allopurinol Controlled in Gout Patients | Phase 3 | Completed | 2202 | Centro de Investigacion en Reumatología y Especialidades Médicas S.A.S (CIREEM S.A.S) · Servimed S.A.S. · IPS Medicos Internistas de Caldas SAS y 1 centro(s) más | 2023-03-30 – 2025-05-06 |
| [NCT00819585](https://clinicaltrials.gov/study/NCT00819585) | A Study of the Efficacy of Canakinumab in Prevention of Acute Flares in Chronic Gout Patients Initiating Allopurinol Therapy (Core Study) and a Long-t… | Phase 2 | Completed | 432 | Novartis Investigative Site · Fundación Cardiovascular de Colombia | 2008-12 – 2010-08 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-allopurinol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 11415 | ALOPURINOL 300 MG | TABLETA | ALOPURINOL | Vigente |
| 18777 | UROCUAD® TABLETAS 100 MG. | TABLETA | ALOPURINOL | Vigente |
| 19966240 | ALLO TABLETA | TABLETA | ALOPURINOL | Vigente |
| 20049088 | ALOPURINOL 100 MG TABLETA | TABLETA | ALOPURINOL | Vigente |
| 20222454 | ZYLOPRIM 100MG TABLETAS | TABLETA | ALOPURINOL | Vigente |

Se muestran 5 de 12 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-allopurinol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Allopurinol los datos contienen 12 registro(s): 9 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 9 |
| Titular del registro | MEMPHIS PRODUCTS S.A. | 2 |
| Titular del registro | TEOFARMA S.R.L. | 2 |
| Titular del registro | ASPEN LABS S.A. DE C.V.. | 2 |
| Titular del registro | LABORATORIOS NEOLTDA. | 1 |
| Titular del registro | ASPEN LABS S.A. DE C.V. | 1 |
| Titular del registro | I.D. PHARMA - L.A.B. S.A.S. | 1 |
| Descripción ATC | ALOPURINOL | 9 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 9 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-allopurinol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones o enfermedades de precaución (grafo de conocimiento, no texto del prospecto):** enfermedad hepática, enfermedad de la vesícula biliar, función renal alterada, vasculitis por hipersensibilidad, angeítis leucocitoclástica cutánea, vasculitis cutánea alérgica y enfermedad por anticuerpos antimembrana basal glomerular.
- **Interacciones y diana farmacológica:** el alopurinol actúa sobre la xantina deshidrogenasa (XDH, humana). No se dispone de otras interacciones farmacológicas con nivel de gravedad.
- **Señales relevantes para la indicación predicha:** existen reportes antiguos de posible efecto porfirinogénico en modelos animales, y la enfermedad hepática figura entre las condiciones de precaución. Esto exige cautela especial en porfiria hepática.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y la literatura disponible no estudia el alopurinol en porfiria; el puntaje alto de TxGNN proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Además, existe una posible señal de seguridad (efecto porfirinogénico en animales) y en Colombia el medicamento está comercializado, con 9 registros sanitarios vigentes.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre alopurinol y porfirias (seguridad porfirinogénica, hemo oxigenasa, citocromo P450).
- Estudios preclínicos que evalúen directamente el efecto del alopurinol sobre ALAS1 y el metabolismo del hemo.
- Datos de mecanismo de acción detallados (por ejemplo, desde DrugBank).
- Obtener y analizar advertencias y contraindicaciones del prospecto en el sitio de INVIMA.
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-allopurinol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, dado que no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-allopurinol-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 3 → 9 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 9 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

