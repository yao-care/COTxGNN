---
layout: default
title: Gefitinib
parent: Solo Predicción del Modelo (L5)
nav_order: 310
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-23
description: "Gefitinib: nueva indicación predicha, Fibromatosis gingival (nivel de evidencia L5). Indicación original: Gefitinib"
monitor_inn: "GEFITINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
---

# Gefitinib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Gefitinib: De Cáncer de Pulmón (EGFR) a Fibromatosis Gingival
{: .text-alpha }

## Resumen en Una Frase

Gefitinib es un inhibidor de la tirosina quinasa del receptor EGFR. Los registros sanitarios colombianos solo indican "gefitinib" como indicación aprobada, sin detalle de la enfermedad.
El modelo TxGNN predice que podría ser efectivo para **fibromatosis gingival**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección. Es una predicción basada únicamente en el modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Gefitinib (el registro sanitario no detalla la enfermedad) |
| Nueva Indicación Predicha | Fibromatosis gingival |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Gefitinib (traducción no oficial): «El receptor del factor de crecimiento epidérmico (EGFR) se expresa en la superficie celular tanto de células normales como de células cancerosas y desempeña un papel en los procesos de crecimiento y proliferación celular. Se ha identificado que algunas mutaciones activadoras del EGFR (deleción del exón 19 o mutación puntual L858R del exón 21) en células de NSCLC contribuyen a promover el crecimiento de las células tumorales, bloquear la apoptosis, aumentar la producción de factores angiogénicos y facilitar los procesos de metástasis. […] El gefitinib inhibe de forma reversible la actividad cinasa del EGFR de tipo salvaje y de ciertas mutaciones activadoras del EGFR, lo que impide la autofosforilación de los residuos de tirosina asociados al receptor, inhibiendo así la señalización posterior y bloqueando la proliferación dependiente del EGFR.» Texto original en inglés: "The epidermal growth factor receptor (EGFR) is expressed on the cell surface of both normal and cancer cells and plays a role in the processes of cell growth and proliferation. Some EGFR activating mutations (exon 19 deletion or exon 21 point mutation L858R) within NSCLC cells have been identified as contributing to the promotion of tumor cell growth, blocking of apoptosis, increasing the production of angiogenic factors and facilitating the processes of metastasis. […] Gefitinib reversibly inhibits the kinase activity of wild-type and certain activating mutations of EGFR, preventing autophosphorylation of tyrosine residues associated with the receptor, thereby inhibiting further downstream signaling and blocking EGFR-dependent proliferation." ([DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41), versión del 2023-02-28; consultado el 2026-11-19). Según la información conocida, gefitinib es un inhibidor selectivo de la tirosina quinasa del receptor del factor de crecimiento epidérmico (EGFR), y su eficacia en el cáncer de pulmón de células no pequeñas con mutaciones de EGFR está documentada en la literatura revisada.

La señal de EGFR/ErbB tiene un papel teórico en la proliferación de fibroblastos, lo que podría vincularse de forma especulativa con la fibromatosis gingival, una condición de sobrecrecimiento del tejido conectivo de la encía. Sin embargo, no hay evidencia específica de encía, y la similitud con la indicación original no ha sido evaluada.

Por ello, esta predicción debe considerarse una hipótesis generada por el modelo, no un hallazgo respaldado por datos clínicos.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Otras Predicciones Evaluadas (Contexto)

Entre las 10 principales predicciones del modelo, ninguna supera el nivel L4. Todas tienen recomendación Hold:

<!-- review:begin co-lic-20261105-gefitinib-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros están cancelados; actualmente no hay productos con registro vigente." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-gefitinib-1 -->

| Rango | Enfermedad Predicha | Puntaje TxGNN | Nivel | Observación |
|------|------|------|------|------|
| 1 | Fibromatosis gingival | 0.9989 | L5 | Solo predicción |
| 2 | Fibroma de pulmón | 0.9986 | L5 | Solo predicción; probable inferencia desde el uso en cáncer de pulmón |
| 3 | Miopatía por cuerpos de inclusión con enfermedad de Paget y/o demencia frontotemporal | 0.9986 | L5 | Causada por mutaciones de VCP; sin vínculo plausible con EGFR |
| 4 | Hamartoma de pulmón | 0.9986 | L5 | Solo predicción |
| 5 | Carcinoma del hilio pulmonar | 0.9986 | L4 | Un reporte de caso; dentro de la indicación establecida de cáncer de pulmón |
| 6 | Neoplasia benigna de pulmón | 0.9985 | L4 | Literatura sobre CPNM maligno; evidencia indirecta |
| 7 | Síndrome de leucomelanodermia-infantilismo-discapacidad intelectual-hipodoncia-hipotricosis | 0.9984 | L5 | La literatura trata sobre toxicidades de gefitinib, no sobre este síndrome |
| 8 | Tumor de células germinales de pulmón | 0.9984 | L4 | Un ensayo con relevancia tangencial (NCT00068497) |
| 9 | Neoplasia del surco pulmonar | 0.9984 | L4 | Evidencia indirecta; en gran parte dentro de la indicación de cáncer de pulmón |
| 10 | Epidermólisis bullosa de la unión | 0.9984 | L5 | Solo predicción; las toxicidades cutáneas de gefitinib plantean un riesgo |

---

<!-- review:begin co-lt-20261225-gefitinib-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Gefitinib como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00077025](https://clinicaltrials.gov/study/NCT00077025) | Comparing Anastrozole-Placebo to the Combination Anastrozole-ZD1839 in Postmenopausal Patients With Estrogen Receptor and/or Progesterone Receptor Met… | Phase 2 | Completed | 174 | Research Site | 2004-01 – 2013-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-gefitinib-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20187314 | GEFTRA® 250 MG | TABLETA RECUBIERTA | GEFITINIB | Vigente |
| 20211358 | GRACETIB® 250 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | GEFITINIB | Vigente |
| 20217433 | GEFBOOK® 250 | TABLETA RECUBIERTA | GEFITINIB | Temp. no comerc - Vigente |
| 20150402 | GEFTICIP® TABLETA RECUBIERTA 250 MG | TABLETA RECUBIERTA | GEFITINIB | Temp. no comerc - Vigente |
| 20165119 | GEFINEX® | TABLETA RECUBIERTA | GEFITINIB | Temp. no comerc - Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de tirosina quinasa de EGFR) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Función hepática, función respiratoria (síntomas de neumonitis/enfermedad pulmonar intersticial), hemograma; la literatura revisada también menciona vigilancia cardiaca (prolongación del QT) y toxicidad cutánea |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-gefitinib-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Gefitinib los datos contienen 7 registro(s): 2 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 2 |
| Titular del registro | HETERO LABS LIMITED | 1 |
| Titular del registro | CLINICOS Y HOSPITALARIOS DE COLOMBIA S.A.S. | 1 |
| Descripción ATC | GEFITINIB | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-gefitinib-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no del prospecto)**: enfermedad hepática, enfermedad de la vesícula biliar, enfermedad pulmonar intersticial, fibrosis pulmonar y fibrosis pulmonar postinflamatoria.
- **Riesgos descritos en la literatura**: neumonitis aguda/enfermedad pulmonar intersticial (con un caso fatal reportado), prolongación del QT, eventos cardiovasculares (un caso de infarto de miocardio recurrente) y reacciones cutáneas (erupción acneiforme, paroniquia, xerosis).
- **Interacciones farmacológicas**: se identificaron 100 interacciones en total. Las listadas son de nivel moderado e incluyen:
  - Antiácidos y reductores de ácido: famotidina, ranitidina, cimetidina, nizatidina, omeprazol, esomeprazol, lansoprazol, dexlansoprazol, pantoprazol y rabeprazol.
  - Otros: aprepitant, claritromicina, dexametasona, naltrexona, miconazol, clotrimazol y troglitazona.
  - Nivel desconocido: calcitriol y glimepirida.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal (fibromatosis gingival) solo cuenta con el puntaje del modelo, sin ensayos ni literatura, y no existe un vínculo mecanístico documentado. Además, el perfil de seguridad de gefitinib (neumonitis, toxicidad hepática y cutánea) exige una justificación sólida para cualquier nuevo uso.

<!-- review:begin co-lic-20261105-gefitinib-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registros sanitarios vigentes en Colombia y el perfil de seguridad de gefitinib (neumonitis, toxicidad hepática y cutánea) exige una justificación sólida para cualquier nuevo uso." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-gefitinib-2 -->

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de INVIMA para obtener advertencias y contraindicaciones oficiales.
- Obtener datos del mecanismo de acción desde DrugBank.
- Realizar estudios preclínicos o de mecanismo sobre la señal EGFR en fibroblastos gingivales.
- Revisar si el sobrecrecimiento gingival tiene alternativas terapéuticas con mejor perfil de seguridad.
- Evaluar la viabilidad regulatoria, dado que los 2 registros están vigentes y el medicamento está comercializado.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cuatro registros están cancelados; actualmente no hay productos con registro vigente" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay registros sanitarios vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

