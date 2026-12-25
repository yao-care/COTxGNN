---
layout: default
title: Dupilumab
parent: Evidencia Moderada (L3-L4)
nav_order: 241
evidence_level: L3
indication_count: 9
last_modified_at: 2026-11-24
description: "Dupilumab: nueva indicación predicha, Bronquitis (nivel de evidencia L3). Indicación original: No especificada en el registro (el texto aprobado solo indica \"DUPILU…"
monitor_inn: "DUPILUMAB"
predicted_indications: ["bronchitis", "acne keloid", "exanthem (disease)", "neonatal dermatomyositis", "acrodermatitis chronica atrophicans", "amyopathic dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy"]
---

# Dupilumab
{: .fs-9 }

Nivel de evidencia: **L3** | Indicaciones predichas: **9** 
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

## Dupilumab: De Indicación Original (sin especificar en el registro) a Bronquitis
{: .text-alpha }

## Resumen en Una Frase

Dupilumab es un anticuerpo monoclonal que bloquea la subunidad IL-4Rα; en el registro sanitario colombiano figura únicamente con su nombre genérico, sin una indicación aprobada descrita.
El modelo TxGNN predice que podría ser efectivo para **bronquitis**, pero la evidencia directa es escasa: **1 ensayo clínico** (en rinosinusitis crónica, una enfermedad relacionada pero distinta) y **11 publicaciones**, en su mayoría sobre asma y EPOC tipo 2.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo indica "DUPILUMAB") |
| Nueva Indicación Predicha | Bronquitis |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L3 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dupilumab (traducción no oficial): «Dupilumab es un anticuerpo monoclonal humano IgG4 que inhibe la señalización de la interleucina-4 (IL-4) y la interleucina-13 (IL-13) al unirse específicamente a la subunidad IL-4Rα, compartida por los complejos de receptores de IL-4 e IL-13. Dupilumab inhibe la señalización de IL-4 a través del receptor de tipo I y la señalización tanto de IL-4 como de IL-13 a través del receptor de tipo II.» Texto original en inglés: "Dupilumab is a human monoclonal IgG4 antibody that inhibits interleukin-4 (IL-4) and interleukin-13 (IL-13) signaling by specifically binding to the IL-4Rα subunit shared by the IL-4 and IL-13 receptor complexes. Dupilumab inhibits IL-4 signaling via the Type I receptor and both IL-4 and IL-13 signaling through the Type II receptor." ([DailyMed: Dupixent (dupilumab) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780), versión del 2026-04-22; consultado el 2026-11-19). Según la información conocida de la literatura recuperada, dupilumab bloquea la subunidad IL-4Rα, con lo que inhibe la señalización de IL-4 e IL-13, dos citocinas centrales de la inflamación tipo 2.

Este mecanismo es relevante en enfermedades de la vía aérea con inflamación eosinofílica o tipo 2 alta, como el asma, la EPOC tipo 2 y la bronquitis plástica eosinofílica pediátrica. Dupilumab está bien establecido en asma (estudio de extensión TRAVERSE y metaanálisis de ECA) y existen datos emergentes de práctica real en EPOC, incluido un fenotipo con predominio de bronquitis crónica.

La limitación es que "bronquitis" en general es una condición heterogénea. El beneficio solo es plausible en el subgrupo con inflamación tipo 2. El único ensayo listado estudia rinosinusitis crónica sin pólipos nasales, una afección de la vía aérea superior, por lo que el respaldo para bronquitis es indirecto.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04362501](https://clinicaltrials.gov/study/NCT04362501) | Fase 2 | Completado | 33 | Dupilumab vs. placebo (doble ciego) en rinosinusitis crónica sin pólipos nasales. Muestra actividad en una enfermedad tipo 2 de la vía aérea superior, pero no estudia bronquitis (relevancia baja). |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [30273510](https://pubmed.ncbi.nlm.nih.gov/30273510/) | 2019 | Revisión sistemática / metaanálisis de ECA | J Asthma | Seguridad y eficacia de dupilumab en asma no controlada frente a placebo |
| [34597534](https://pubmed.ncbi.nlm.nih.gov/34597534/) | 2022 | Extensión abierta | Lancet Respir Med | TRAVERSE: seguridad y eficacia a largo plazo en asma moderada a grave |
| [42617837](https://pubmed.ncbi.nlm.nih.gov/42617837/) | 2026 | Comparación indirecta ajustada | Chest | Mepolizumab y dupilumab sin diferencia significativa en exacerbaciones de EPOC con fenotipo eosinofílico |
| [42839285](https://pubmed.ncbi.nlm.nih.gov/42839285/) | 2026 | Cohorte multicéntrica de práctica real | Respir Res | Efectividad de dupilumab en EPOC en Alemania |
| [42511891](https://pubmed.ncbi.nlm.nih.gov/42511891/) | 2026 | Serie de casos (uso compasivo) | Biomedicines | 12 pacientes con EPOC tipo 2, con fenotipo de bronquitis crónica |
| [38488768](https://pubmed.ncbi.nlm.nih.gov/38488768/) | 2024 | Revisión | Pediatr Pulmonol | Nuevas terapias para la bronquitis plástica eosinofílica pediátrica |
| [41672525](https://pubmed.ncbi.nlm.nih.gov/41672525/) | 2026 | Reporte de casos | Intern Med | Dos casos de bronquiolitis eosinofílica tratados con biológicos, incluido dupilumab |
| [39904363](https://pubmed.ncbi.nlm.nih.gov/39904363/) | 2025 | Revisión | Tuberc Respir Dis | Terapias farmacológicas para prevenir exacerbaciones de EPOC |
| [42773542](https://pubmed.ncbi.nlm.nih.gov/42773542/) | 2026 | Revisión | Eur J Clin Invest | Actualización en el manejo de la EPOC, de las vías inflamatorias a terapias dirigidas |
| [30196731](https://pubmed.ncbi.nlm.nih.gov/30196731/) | 2018 | Revisión | Expert Opin Pharmacother | Manejo del asma asociada a enfermedades de la vía aérea inducidas por el tabaco |

---

<!-- review:begin co-lt-20261225-dupilumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Dupilumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02134028](https://clinicaltrials.gov/study/NCT02134028) | Long-Term Safety Evaluation of Dupilumab in Patients With Asthma (LIBERTY ASTHMA TRAVERSE) | Phase 3 | Completed | 2282 | Investigational Site Number 170001 · Investigational Site Number 170002 | 2014-08-05 – 2019-10-11 |
| [NCT02414854](https://clinicaltrials.gov/study/NCT02414854) | Evaluation of Dupilumab in Patients With Persistent Asthma (Liberty Asthma Quest) | Phase 3 | Completed | 1902 | Investigational Site Number 170006 · Investigational Site Number 170001 · Investigational Site Number 170002 y 1 centro(s) más | 2015-04-27 – 2017-11-23 |
| [NCT04456673](https://clinicaltrials.gov/study/NCT04456673) | Pivotal Study to Assess the Efficacy, Safety and Tolerability of Dupilumab in Patients With Moderate to Severe COPD With Type 2 Inflammation | Phase 3 | Completed | 935 | Investigational Site Number : 1700002 · Investigational Site Number : 1700007 · Investigational Site Number : 1700005 | 2020-07-06 – 2024-05-27 |
| [NCT02948959](https://clinicaltrials.gov/study/NCT02948959) | Evaluation of Dupilumab in Children With Uncontrolled Asthma | Phase 3 | Completed | 408 | Investigational Site Number 170004 · Investigational Site Number 170002 | 2017-04-21 – 2020-08-26 |
| [NCT03560466](https://clinicaltrials.gov/study/NCT03560466) | Assessment of the Safety and Efficacy of Dupilumab in Children With Asthma (Liberty Asthma Excursion) | Phase 3 | Completed | 378 | Investigational Site Number : 1700004 · Investigational Site Number : 1700002 | 2018-06-21 – 2025-04-01 |
| [NCT02528214](https://clinicaltrials.gov/study/NCT02528214) | Evaluation of Dupilumab in Patients With Severe Steroid Dependent Asthma | Phase 3 | Completed | 210 | Investigational Site Number 170001 · Investigational Site Number 170006 | 2015-10-15 – 2017-11-13 |
| [NCT06389136](https://clinicaltrials.gov/study/NCT06389136) | A Study of Upadacitinib in Adult Participants With Moderate-to-Severe Atopic Dermatitis and Inadequate Response to Dupilumab | Phase 3 | Active Not Recruiting | 184 | Centro de Inmunologia y Genetica CIGE SAS /ID# 266200 · Ips Sura San Diego /ID# 279456 · Centro Integral de Reumatologia del Caribe SAS - Circaribe SAS /ID# 265088 y 2 centro(s) más | 2024-06-14 – 2027-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 7 registros; la tabla muestra 7, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-dupilumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20152069 | DUPIXENT® 300MG | SOLUCION INYECTABLE | DUPILUMAB | Vigente |
| 20156864 | DUPIXENT® 200MG | SOLUCION INYECTABLE | DUPILUMAB | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-dupilumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dupilumab los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Titular del registro | SANOFI-AVENTIS DE COLOMBIA S.A. | 2 |
| Descripción ATC | DUPILUMAB | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dupilumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 53 interacciones. Entre las principales:
  - **Mayores**: adalimumab, baricitinib, certolizumab pegol y cladribina.
  - **Moderadas**: warfarina, roflumilast, alefacept, alemtuzumab, anakinra, azatioprina, canakinumab, ciclosporina, denosumab, dimetilfumarato, diroximel fumarato y la vacuna viva contra el cólera.
  - **Menores**: sales de zinc (acetato, gluconato, sulfato y cloruro).
- **Observaciones de la literatura**: se han descrito conjuntivitis, dermatitis de cabeza y cuello asociada a dupilumab, y reacciones cutáneas paradójicas (como psoriasis pustulosa). Estas observaciones provienen de la literatura recuperada, no del prospecto.

<!-- review:begin co-lic-20261105-dupilumab-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros pertenecen a Sanofi-Aventis de Colombia S.A. y están cancelados; no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dupilumab-2 -->

Para advertencias y contraindicaciones formales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos que evalúen dupilumab en bronquitis. El único ensayo registrado es en rinosinusitis crónica, y el respaldo proviene de datos indirectos en asma y EPOC tipo 2.

<!-- review:begin co-lic-20261105-dupilumab-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único ensayo registrado es en rinosinusitis crónica, y el respaldo proviene de datos indirectos en asma y EPOC tipo 2. Además, los dos registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dupilumab-3 -->

**Para avanzar se necesita:**
- Definir el subgrupo de bronquitis con inflamación tipo 2 (por ejemplo, eosinofilia) donde el beneficio sería plausible.
- Ensayos clínicos específicos en bronquitis crónica o bronquitis eosinofílica.
- Obtener el prospecto del INVIMA para completar advertencias y contraindicaciones.
- Completar los datos del mecanismo de acción consultando DrugBank.

<!-- review:begin co-lic-20261031-dupilumab-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Completar los datos del mecanismo de acción consultando DrugBank. / Aclarar la situación regulatoria en Colombia (registros cancelados)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-dupilumab-1 -->

---

**Nota sobre otras predicciones:** las predicciones del modelo (queloide acneiforme, exantema, dermatomiositis, entre otras) tienen evidencia nula o muy limitada (niveles L3 a L5) y se recomienda mantenerlas en espera.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria en Colombia (registros cancelados)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Ambos registros pertenecen a Sanofi-Aventis de Colombia S.A. y están cancelados; no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, los dos registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dupixent (dupilumab) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 7 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

