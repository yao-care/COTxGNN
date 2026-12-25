---
layout: default
title: Vilanterol
parent: Solo Predicción del Modelo (L5)
nav_order: 658
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
monitor_inn: "VILANTEROL"
predicted_indications: ["hyperlucent lung", "tracheal stenosis", "bronchial neoplasm (disease)", "respiratory malformation", "tracheal calcification", "laryngotracheitis"]
description: "Vilanterol: nueva indicación predicha, Hyperlucent lung (nivel de evidencia L5). Indicación original: VILANTEROL Y BROMURO UMECLIDINUM"
---

# Vilanterol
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

## Vilanterol: Hyperlucent lung
{: .text-alpha }

## Resumen en Una Frase

Vilanterol es un agonista beta2 de acción prolongada (LABA), registrado en Colombia como parte de la combinación con bromuro de umeclidinio (ANORO® ELLIPTA®).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | VILANTEROL Y BROMURO UMECLIDINUM |
| Nueva Indicación Predicha | Hyperlucent lung |
| Puntaje de Predicción TxGNN | 0.9972 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para fluticasone furoate and vilanterol (combinación que contiene Vilanterol) (traducción no oficial): «Los efectos farmacológicos de los fármacos agonistas beta 2 -adrenérgicos, incluido el vilanterol, se atribuyen, al menos en parte, a la estimulación de la adenilciclasa intracelular, la enzima que cataliza la conversión del trifosfato de adenosina (ATP) en 3′,5′-adenosín monofosfato cíclico (AMP cíclico).» Texto original en inglés: "The pharmacologic effects of beta 2 -adrenergic agonist drugs, including vilanterol, are at least in part attributable to stimulation of intracellular adenyl cyclase, the enzyme that catalyzes the conversion of adenosine triphosphate (ATP) to cyclic-3′,5′-adenosine monophosphate (cyclic AMP)." ([DailyMed: fluticasone furoate and vilanterol prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a761487-c300-451a-8537-3196c00c11b5), versión del 2024-11-21; consultado el 2026-11-19). Según la información conocida, vilanterol es un agonista beta2-adrenérgico de acción prolongada que relaja el músculo liso de las vías respiratorias y produce broncodilatación sostenida, con actividad de aproximadamente 24 horas que permite una sola dosis diaria.

La indicación original (combinación con umeclidinio, un antagonista muscarínico de acción prolongada) ya corresponde al tratamiento de mantenimiento de la EPOC. Vilanterol también se ha estudiado combinado con furoato de fluticasona (FF/VI) y en terapia triple (FF/UMEC/VI).

Esto explica la solidez de la evidencia, pero también implica que el valor del análisis como reposicionamiento es limitado.

<!-- review:begin co-lic-20261031-vilanterol-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Esto explica la solidez de la evidencia, pero también implica que el valor del análisis como reposicionamiento es limitado. El estado local de mercado (solo registro cancelado) puede afectar la disponibilidad en Colombia, aunque no la evidencia clínica." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-vilanterol-1 -->

---

## Evidencia de Ensayos Clínicos

Se muestran los ensayos más relevantes de los 28 identificados (priorizando fase 3 completados y con mayor relevancia directa).

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT05062304](https://clinicaltrials.gov/study/NCT05062304) | N/A (diseño de ECA fase 3 pivotal) | Completado | 17281 | IMPACT: terapia triple FF/UMEC/VI una vez al día frente a terapia dual en EPOC |
| [NCT03162055](https://clinicaltrials.gov/study/NCT03162055) | Fase 3 | Completado | 1119 | AERISTO: glicopirronio/formoterol vs. umeclidinio/vilanterol durante 24 semanas en EPOC moderada a muy grave |
| [NCT01777334](https://clinicaltrials.gov/study/NCT01777334) | Fase 3 | Completado | 905 | Umeclidinio/vilanterol vs. tiotropio durante 24 semanas en EPOC (FEV1 valle) |
| [NCT01342913](https://clinicaltrials.gov/study/NCT01342913) | Fase 3 | Completado | 528 | FF/VI una vez al día vs. salmeterol/fluticasona dos veces al día en EPOC (función pulmonar 24 h) |
| [NCT01323621](https://clinicaltrials.gov/study/NCT01323621) | Fase 3 | Completado | 512 | FF/VI 100/25 vs. fluticasona propionato/salmeterol en EPOC, perfil de 24 horas |
| [NCT02487446](https://clinicaltrials.gov/study/NCT02487446) | Fase 3 | Completado | 357 | Indacaterol/glicopirronio vs. umeclidinio/vilanterol en EPOC moderada a grave |
| [NCT01716520](https://clinicaltrials.gov/study/NCT01716520) | Fase 3 | Completado | 182 | Estudio cruzado de umeclidinio, vilanterol y su combinación en EPOC |
| [NCT01706198](https://clinicaltrials.gov/study/NCT01706198) | Fase 3 | Completado | 4233 | Efectividad de FF/VI frente al tratamiento habitual en asma durante 12 meses |
| [NCT02301975](https://clinicaltrials.gov/study/NCT02301975) | Fase 3 | Completado | 1526 | FF/VI vs. fluticasona/salmeterol en asma ya controlada (no inferioridad) |
| [NCT01686633](https://clinicaltrials.gov/study/NCT01686633) | Fase 3 | Completado | 1040 | FF/VI 200/25 y 100/25 vs. FF en asma persistente |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [29668352](https://pubmed.ncbi.nlm.nih.gov/29668352/) | 2018 | ECA | N Engl J Med | Terapia triple en un solo inhalador frente a terapia dual en EPOC (IMPACT) |
| [28375647](https://pubmed.ncbi.nlm.nih.gov/28375647/) | 2017 | ECA | Am J Respir Crit Care Med | Estudio FULFIL: terapia triple una vez al día en EPOC |
| [32162970](https://pubmed.ncbi.nlm.nih.gov/32162970/) | 2020 | ECA (análisis post hoc) | Am J Respir Crit Care Med | Reducción de mortalidad por todas las causas con FF/UMEC/VI frente a UMEC/VI |
| [32918892](https://pubmed.ncbi.nlm.nih.gov/32918892/) | 2021 | ECA | Lancet Respir Med | CAPTAIN: FF/UMEC/VI vs. FF/VI en asma no controlada adecuadamente (fase 3A) |
| [35849317](https://pubmed.ncbi.nlm.nih.gov/35849317/) | 2022 | Metaanálisis en red | Adv Ther | Comparación de FF/UMEC/VI con otras terapias duales y triples en EPOC |
| [39696097](https://pubmed.ncbi.nlm.nih.gov/39696097/) | 2024 | Revisión sistemática y metaanálisis | BMC Pulm Med | Eficacia comparativa de umeclidinio/vilanterol frente a otros broncodilatadores en EPOC |
| [31389190](https://pubmed.ncbi.nlm.nih.gov/31389190/) | 2019 | Revisión sistemática | Clin Respir J | Combinación fija umeclidinio/vilanterol en pacientes con EPOC |
| [39797646](https://pubmed.ncbi.nlm.nih.gov/39797646/) | 2024 | Estudio de cohorte | BMJ | Efectividad y seguridad comparada de terapias triples en un solo inhalador en la práctica clínica |
| [41729543](https://pubmed.ncbi.nlm.nih.gov/41729543/) | 2026 | Efectividad comparada | JAMA Intern Med | Efectividad y seguridad de inhaladores LAMA-LABA en EPOC |
| [24909949](https://pubmed.ncbi.nlm.nih.gov/24909949/) | 2014 | Revisión | Expert Rev Clin Pharmacol | Umeclidinio y vilanterol combinados: mejora de FEV1 frente a cada fármaco por separado |

---

<!-- review:begin co-lt-20261225-vilanterol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Vilanterol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01313676](https://clinicaltrials.gov/study/NCT01313676) | Study to Evaluate the Effect of Fluticasone Furoate/Vilanterol on Survival in Subjects With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 16568 | GSK Investigational Site | 2011-01-25 – 2015-07-15 |
| [NCT02164513](https://clinicaltrials.gov/study/NCT02164513) | A Study Comparing the Efficacy, Safety and Tolerability of Fixed Dose Combination (FDC) of FF/UMEC/VI With the FDC of FF/VI and UMEC/VI; Administered… | Phase 3 | Completed | 10355 | GSK Investigational Site | 2014-06-30 – 2017-07-17 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-vilanterol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20073341 | ANORO® ELLIPTA® | POLVO PARA INHALACION | VILANTEROL Y BROMURO UMECLIDINUM | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-vilanterol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Vilanterol los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO PARA INHALACION | 1 |
| Titular del registro | GLAXOSMITHKLINE COLOMBIA S.A. | 1 |
| Descripción ATC | VILANTEROL Y BROMURO UMECLIDINUM | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-vilanterol-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones, de las cuales se muestran las primeras 20 revisadas:
  - **Moderadas**: antidiabéticos (acarbosa, albiglutida, alogliptina, canagliflozina, clorpropamida, dapagliflozina, dulaglutida, empagliflozina), simpaticomiméticos (efedrina, epinefrina, dietilpropión), y fármacos que prolongan el intervalo QT o se asocian a ello (cisaprida, claritromicina, dolasetrón).
  - **Menores**: corticosteroides (beclometasona, betametasona, budesonida, dexametasona).

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen múltiples ensayos de fase 3 completados y ECA publicados que respaldan la eficacia de vilanterol en EPOC y asma (nivel de evidencia L1). Sin embargo, se trata del uso ya establecido del fármaco, no de un reposicionamiento.

<!-- review:begin co-lic-20261105-vilanterol-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, se trata del uso ya establecido del fármaco, no de un reposicionamiento, y el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vilanterol-2 -->

**Para avanzar se necesita:**
- Aclarar la situación regulatoria local ante INVIMA
- Obtener el prospecto para completar advertencias y contraindicaciones
- Confirmar los datos del mecanismo de acción desde una fuente primaria
- Revisar el manejo clínico de las interacciones con antidiabéticos, simpaticomiméticos y fármacos que prolongan el QT

<!-- review:begin co-lic-20261125b-vilanterol-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: ": motivo de la cancelación del registro y vías para una nueva solicitud ante INVIMA" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-vilanterol-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "El estado local de mercado (solo registro cancelado) puede afectar la disponibilidad en Colombia, aunque no la evidencia clínica" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: fluticasone furoate and vilanterol prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a761487-c300-451a-8537-3196c00c11b5) |
| 2026-11-25 | Eliminado: «motivo de la cancelación del registro y vías para una nueva solicitud…» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

