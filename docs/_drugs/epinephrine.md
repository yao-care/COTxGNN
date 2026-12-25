---
layout: default
title: Epinephrine
parent: Solo Predicción del Modelo (L5)
nav_order: 257
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-25
description: "Epinephrine: nueva indicación predicha, Enfermedad pulmonar obstructiva (nivel de evidencia L5). Indicación original: Epinefrina"
monitor_inn: "Epinephrine"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
---

# Epinephrine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Epinefrina: De Indicación Original No Especificada a Enfermedad Pulmonar Obstructiva
{: .text-alpha }

## Resumen en Una Frase

La epinefrina (adrenalina) cuenta en Colombia con registros sanitarios cuyo texto de indicación aprobada se limita al nombre del producto ("Epinefrina"), por lo que no se dispone de una indicación original detallada.
El modelo TxGNN predice que podría ser efectiva para **enfermedad pulmonar obstructiva**,
con **15 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección.

<!-- review:begin co-lic-20261112-epinephrine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "cuenta en Colombia con un registro sanitario cuyo texto" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-epinephrine-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Epinefrina (el registro sanitario no detalla una indicación específica) |
| Nueva Indicación Predicha | Enfermedad pulmonar obstructiva |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 15) |
| Número de Registros Sanitarios | 15 (vigentes: 12) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Epinephrine (traducción no oficial): «La epinefrina actúa sobre los receptores alfa y beta-adrenérgicos. Mediante su acción sobre los receptores alfa-adrenérgicos, la epinefrina reduce la vasodilatación y el aumento de la permeabilidad vascular que se producen durante la anafilaxia, los cuales pueden provocar una pérdida de volumen de líquido intravascular e hipotensión.» Texto original en inglés: "Epinephrine acts on both alpha and beta-adrenergic receptors. Through its action on alpha-adrenergic receptors, epinephrine lessens the vasodilation and increased vascular permeability that occurs during anaphylaxis, which can lead to loss of intravascular fluid volume and hypotension." ([DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf), versión del 2026-09-18; consultado el 2026-11-19). Según la farmacología conocida, la epinefrina es un agonista adrenérgico no selectivo (alfa y beta). La activación de los receptores beta-2 relaja el músculo liso bronquial y produce broncodilatación, lo que es coherente con el alivio de la obstrucción reversible de la vía aérea en el asma.

Además, la vasoconstricción mucosa mediada por receptores alfa-1 puede reducir el edema de la vía aérea, algo relevante en la bronquiolitis y el crup. El puntaje alto de TxGNN (0.9971) es consistente con esta farmacología.

Cabe señalar que la indicación original y el mecanismo de acción no constan en los datos. Parte de la evidencia corresponde a formulaciones inhaladas (E004, Primatene Mist) o a la vía intramuscular, que no coinciden con la solución inyectable registrada en Colombia.

<!-- review:begin co-lic-20261105-epinephrine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Cabe señalar que la indicación original y el mecanismo de acción no constan en los datos, y que el único registro sanitario está cancelado, por lo que debe verificarse la situación regulatoria de formulaciones específicas." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-epinephrine-1 -->

---

## Evidencia de Ensayos Clínicos

Se listan los 10 ensayos más relevantes (de 15 identificados), priorizando los de mayor fase y relevancia directa.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01357642](https://clinicaltrials.gov/study/NCT01357642) | Fase 3 | Completado | 373 | Eficacia y seguridad a 12 semanas de epinefrina inhalada (HFA-MDI) frente a placebo y Primatene Mist en adolescentes y adultos con asma |
| [NCT01476904](https://clinicaltrials.gov/study/NCT01476904) | Fase 3 | Completado | 208 | Extensión de seguridad de 3 meses (perfil de 6 meses) de epinefrina inhalada frente a placebo en asma |
| [NCT01460511](https://clinicaltrials.gov/study/NCT01460511) | Fase 3 | Completado | 70 | E004 frente a placebo durante 4 semanas en niños de 4 a 11 años con asma |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Fase 3 | Completado | 28 | Estudio cruzado de dosis única de E004 en niños con asma |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Fase 4 | Completado | 49 | Epinefrina intramuscular como adyuvante de broncodilatadores inhalados en exacerbación grave de asma pediátrica |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Fase 4 | Completado | 120 | Piloto de epinefrina, dexametasona y solución salina hipertónica en bronquiolitis infantil |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Fase 4 | Desconocido | 500 | Tratamiento inhalado óptimo en bronquiolitis aguda en menores de 12 meses |
| [NCT04207840](https://clinicaltrials.gov/study/NCT04207840) | Fase 4 | Completado | 28 | Exposición sistémica de Primatene Mist frente a epinefrina intramuscular y ProAir en adultos sanos (enfoque farmacocinético) |
| [NCT01255709](https://clinicaltrials.gov/study/NCT01255709) | Fase 2 | Completado | 24 | Estudio farmacocinético cruzado de epinefrina inhalada en voluntarios sanos |
| [NCT00114478](https://clinicaltrials.gov/study/NCT00114478) | No aplica | Desconocido | 600 | Epinefrina frente a albuterol en bronquiolitis |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35093318](https://pubmed.ncbi.nlm.nih.gov/35093318/) | 2022 | ECA | The Journal of Pediatrics | Ensayo pragmático de corticosteroides y epinefrina nebulizada en bronquiolitis en cuidados intensivos pediátricos |
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | Metaanálisis en red | Pediatrics | Comparación de intervenciones para bronquiolitis en atención aguda |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | Revisión sistemática | Cochrane Database Syst Rev | Epinefrina para bronquiolitis |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | Revisión sistemática | Cochrane Database Syst Rev | Epinefrina para bronquiolitis (versión anterior) |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | Revisión | Emerg Med Clin North Am | Evaluación y manejo de exacerbaciones de asma y EPOC en urgencias |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | Revisión | Expert Rev Respir Med | Estrategias terapéuticas en bronquiolitis pediátrica: epinefrina racémica, corticosteroides, solución salina hipertónica y oxigenoterapia de alto flujo |
| [21157348](https://pubmed.ncbi.nlm.nih.gov/21157348/) | 2011 | Revisión | Curr Opin Pediatr | Actualización del manejo de la bronquiolitis |
| [23393929](https://pubmed.ncbi.nlm.nih.gov/23393929/) | 2012 | Revisión | Duodecim | Bronquiolitis: la epinefrina racémica inhalada como opción cuando se requiere |
| [11940264](https://pubmed.ncbi.nlm.nih.gov/11940264/) | 2002 | Revisión | Critical Care | Revisión clínica del asma grave |
| [20876171](https://pubmed.ncbi.nlm.nih.gov/20876171/) | 2010 | Análisis económico | Pediatrics | Costo-efectividad de epinefrina y dexametasona en bronquiolitis |

---

<!-- review:begin co-lt-20261225-epinephrine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Epinephrine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT04166890](https://clinicaltrials.gov/study/NCT04166890) | Comparison of the Efficacy and Safety of Two Homologous Active Principles for Local Dental Anesthesia | Phase 4 | Completed | 179 | University of Antioquia | 2018-09-04 – 2020-03-30 |
| [NCT06648265](https://clinicaltrials.gov/study/NCT06648265) | EFFECTS OF TRANEXAMIC ACID IN TUMESCENT SOLUTION FOR LIPOSUCTION PROCEDURES | Phase 4 | Completed | 78 | Clinica Dhara | 2022-01-20 – 2024-06-13 |
| [NCT03950700](https://clinicaltrials.gov/study/NCT03950700) | Bupivacaine in the Treatment of Postoperative Pain of Impacted Third Molar Extraction | Phase 4 | Completed | 40 | CES University | 2019-06-01 – 2020-01-01 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-epinephrine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19927232 | NEWCAINA® 2% E80 | SOLUCION INYECTABLE | LIDOCAINA COMBINACIONES | Vigente |
| 19929371 | LIDOCAINA 2% E-100 | SOLUCION INYECTABLE | LIDOCAINA COMBINACIONES | Vigente |
| 19930286 | EPINEFRINA (ADRENALINA) 1 MG /1MLSOLUCION INYECTABLE | SOLUCION INYECTABLE | EPINEFRINA | Vigente |
| 19933337 | ODONTOCAINA ® 2% | SOLUCION INYECTABLE | MEPIVACAINA COMBINACIONES | Vigente |
| 19987519 | ARTHEEK(R) ARTICAINA AL 4% CON EPINEFRINA 1:100.000 | SOLUCION INYECTABLE | EPINEFRINA | Vigente |

Se muestran 5 de 15 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-epinephrine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Epinephrine los datos contienen 15 registro(s): 12 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 12 |
| Titular del registro | PRODUCTORA Y COMERCIALIZADORA ODONTOLOGICANEW STETIC S.A. | 5 |
| Titular del registro | PRODUCTORA Y COMERCIALIZADORA ODONTOLOGICA NEW STETIC S.A. | 2 |
| Titular del registro | LABORATORIOS SANDERSON S.A. | 1 |
| Titular del registro | SPECIALITES SEPTODONT S.A.S | 1 |
| Titular del registro | LABORATORIO BIOSANO S.A. | 1 |
| Titular del registro | LABORATORIOS RYAN DE COLOMBIA S.A.S | 1 |
| Titular del registro | otros 1 valor(es) | 1 |
| Descripción ATC | EPINEFRINA | 5 |
| Descripción ATC | LIDOCAINA COMBINACIONES | 4 |
| Descripción ATC | ARTICAINA COMBINACIONES | 2 |
| Descripción ATC | MEPIVACAINA COMBINACIONES | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-epinephrine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** el grafo de conocimiento TxGNN (PrimeKG) asocia la epinefrina con contraindicación en las siguientes condiciones: hipertensión, enfermedad cardiovascular y cardiopatía, infarto de miocardio, enfermedad coronaria, fibrilación auricular, trastornos de la conducción cardíaca, paro cardíaco súbito, diabetes mellitus y cetoacidosis diabética, hipertiroidismo, glaucoma de ángulo cerrado, epilepsia, enfermedad hepática e insuficiencia hepática, enfermedad renal, hiperplasia prostática benigna, enfermedad de la vesícula biliar, deficiencia de potasio, miastenia gravis, insuficiencia respiratoria, hemoglobinopatía y deficiencia de butirilcolinesterasa, entre otras.
- **Interacciones farmacológicas:** se identificaron 100 interacciones. Entre las de nivel **mayor** figuran los antidepresivos tricíclicos **amitriptilina** y **amoxapina**. Entre las de nivel **moderado** se incluyen betabloqueadores (acebutolol, atenolol, betaxolol), agonistas beta-2 (formoterol, salbutamol, arformoterol), estimulantes (metilfenidato, anfetamina, atomoxetina, benzfetamina), antidiabéticos (acarbosa, acetohexamida, albiglutida, alogliptina) y antipsicóticos (amisulprida, aripiprazol, asenapina).

Para advertencias y contraindicaciones del prospecto, consultar el inserto del producto, ya que no se dispone de esa información en los datos compilados.

---

## Otras Indicaciones Predichas (Contexto)

| Indicación | Puntaje TxGNN | Nivel de Evidencia | Recomendación |
|------|------|------|------|
| Anafilaxia inducida por ejercicio dependiente de alimentos | 0.9957 | L5 | Pregunta de investigación. La epinefrina ya es el tratamiento estándar de primera línea en anafilaxia, por lo que se trata más de práctica establecida que de reposicionamiento; no hay ensayos específicos |
| Síndrome de Rienhoff | 0.9957 | L5 | Hold. Sin ensayos ni literatura y sin vínculo mecanístico plausible; el agonismo adrenérgico podría implicar riesgo cardiovascular en trastornos del tejido conectivo |
| Malformación respiratoria | 0.9956 | L3 | Pregunta de investigación. Solo un ensayo de Fase 1 en taquipnea transitoria del recién nacido (que no es una malformación estructural); la literatura es heterogénea y poco relacionada |

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Para enfermedad pulmonar obstructiva existen tres ensayos de Fase 3 completados con epinefrina inhalada en asma (más de 600 participantes en conjunto), además de revisiones sistemáticas Cochrane en bronquiolitis. Sin embargo, la evidencia corresponde en gran parte a formulaciones inhaladas, por lo que se recomienda avanzar con salvaguardas.

<!-- review:begin co-lic-20261105-epinephrine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, la evidencia corresponde en gran parte a formulaciones inhaladas, y el único registro colombiano (solución inyectable) está cancelado, por lo que se recomienda avanzar con salvaguardas." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-epinephrine-2 -->

**Para avanzar se necesita:**
- Verificar la situación regulatoria actual de la epinefrina en Colombia y la disponibilidad de formulaciones vigentes (inhalada o inyectable) compatibles con la evidencia.
- Obtener el prospecto en INVIMA para completar advertencias y contraindicaciones.
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir la población objetivo (asma, EPOC o bronquiolitis), ya que la evidencia es heterogénea entre adultos y niños.
- Plan de monitoreo cardiovascular, dadas las numerosas contraindicaciones cardiovasculares y las interacciones mayores con antidepresivos tricíclicos.
- Considerar la anafilaxia inducida por ejercicio dependiente de alimentos solo como línea de investigación secundaria, y mantener en espera el síndrome de Rienhoff.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y que el único registro sanitario está cancelado, por lo que debe verificarse la situación regulatoria de formulaciones específicas" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el único registro colombiano (solución inyectable) está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

