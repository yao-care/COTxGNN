---
layout: default
title: Prednisolone
parent: Evidencia Alta (L1-L2)
nav_order: 530
evidence_level: L2
indication_count: 9
last_modified_at: 2026-11-24
description: "Prednisolone: nueva indicación predicha, Alopecia areata (nivel de evidencia L2). Indicación original: Prednisolona"
monitor_inn: "Prednisolone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "prolapse of lacrimal gland"]
---

# Prednisolone
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **9** 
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

## Prednisolona: De Prednisolona (uso oftálmico y oral) a Alopecia Areata
{: .text-alpha }

## Resumen en Una Frase

Prednisolona es un glucocorticoide sintético con acción antiinflamatoria e inmunosupresora, registrado en Colombia en presentaciones oftálmicas (incluida una combinación con fenilefrina) y en formas orales (tabletas, jarabe y solución oral).
El modelo TxGNN predice que podría ser efectivo para **alopecia areata**, con **0 ensayos clínicos registrados** y **20 publicaciones** que actualmente respaldan esta dirección, entre ellas un ensayo aleatorizado controlado con placebo y varias revisiones sistemáticas.

<!-- review:begin co-lic-20261201f-prednisolone-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "y en tabletas orales." Se corrigió la descripción de las formas farmacéuticas (revisión 2026-12-01): la frase se basaba solo en parte de los registros; se contrastó con todos los registros sanitarios de este principio activo en los datos del INVIMA (Código Único de Medicamentos, datos de 2026-03 y estado vigente). Las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201f-prednisolone-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Prednisolona (según el registro INVIMA; no se detalla una indicación específica) |
| Nueva Indicación Predicha | Alopecia areata |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L2 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Prednisolone (traducción no oficial): «La prednisolona es un fármaco esteroide corticosuprarrenal sintético con propiedades predominantemente glucocorticoides. Algunas de estas propiedades reproducen las acciones fisiológicas de los glucocorticosteroides endógenos, pero otras no reflejan necesariamente ninguna de las funciones normales de las hormonas suprarrenales; solo se observan tras la administración de dosis terapéuticas elevadas del fármaco.» Texto original en inglés: "Prednisolone is a synthetic adrenocortical steroid drug with predominantly glucocorticoid properties. Some of these properties reproduce the physiological actions of endogenous glucocorticosteroids, but others do not necessarily reflect any of the adrenal hormones' normal functions; they are seen only after administration of large therapeutic doses of the drug." ([DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1), versión del 2025-06-03; consultado el 2026-11-19). Según la información conocida, la prednisolona actúa sobre el receptor de glucocorticoides (NR3C1) y el receptor de mineralocorticoides (NR3C2), y se usa como antiinflamatorio e inmunosupresor en asma, colitis ulcerosa, enfermedad de Crohn, artritis reumatoide, lupus eritematoso sistémico y EPOC, entre otras.

La alopecia areata es una enfermedad autoinmune mediada por linfocitos T, en la que se pierde el privilegio inmune del folículo piloso. Los glucocorticoides suprimen el infiltrado de linfocitos T citotóxicos alrededor del folículo, lo que ofrece una justificación mecanística directa. El uso de corticosteroides orales en pulsos ya está establecido en la práctica clínica, aunque las recaídas tras suspender el tratamiento y los efectos adversos sistémicos limitan su uso prolongado.

Es importante aclarar que el nivel L2 se basa únicamente en los títulos de la literatura recuperada, sin ensayos registrados, por lo que debe verificarse con los textos completos.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15692475](https://pubmed.ncbi.nlm.nih.gov/15692475/) | 2005 | ECA | J Am Acad Dermatol | Prednisolona oral en pulsos controlada con placebo en alopecia areata; según el resumen, los estudios previos no eran aleatorizados ni controlados con placebo |
| [37870096](https://pubmed.ncbi.nlm.nih.gov/37870096/) | 2023 | Metaanálisis en red | Cochrane Database Syst Rev | Compara tratamientos para alopecia areata (inmunosupresores, estimulantes del crecimiento, inmunoterapia de contacto) |
| [30191561](https://pubmed.ncbi.nlm.nih.gov/30191561/) | 2019 | Revisión sistemática | Australas J Dermatol | Evalúa la evidencia de tratamientos sistémicos, con eficacia variable |
| [37992355](https://pubmed.ncbi.nlm.nih.gov/37992355/) | 2023 | Revisión | Dermatol Pract Concept | Eficacia, recaídas y efectos adversos de la terapia de pulsos con corticosteroides |
| [36461625](https://pubmed.ncbi.nlm.nih.gov/36461625/) | 2023 | Revisión | Pediatr Dermatol | Dosificación y efectos secundarios de pulsos de corticosteroides en niños; los regímenes no están bien establecidos |
| [21572877](https://pubmed.ncbi.nlm.nih.gov/21572877/) | 2009 | Estudio clínico | Dermato-endocrinology | Pulsos de prednisolona a dosis media; parece efectiva en etapas tempranas, pero con efectos secundarios que llevan a suspender |
| [28140540](https://pubmed.ncbi.nlm.nih.gov/28140540/) | 2017 | Cohorte/serie de casos | J Dtsch Dermatol Ges | Corticosteroides sistémicos secuenciales en dosis alta y baja en alopecia areata infantil grave |
| [26179196](https://pubmed.ncbi.nlm.nih.gov/26179196/) | 2015 | Estudio de seguimiento | Dermatol Ther | Pulsos orales más corticosteroide tópico en 65 niños con alopecia areata grave, con seguimiento a largo plazo |
| [30294905](https://pubmed.ncbi.nlm.nih.gov/30294905/) | 2019 | Estudio de mecanismo | J Cosmet Dermatol | Cambios en los niveles de TNF-α como posible mecanismo de los pulsos de esteroides |
| [32779249](https://pubmed.ncbi.nlm.nih.gov/32779249/) | 2020 | Estudio retrospectivo | J Eur Acad Dermatol Venereol | Azatioprina, metotrexato y ciclosporina como ahorradores de esteroides en 138 pacientes con alopecia areata crónica |

---

<!-- review:begin co-lt-20261225-prednisolone-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Prednisolone como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT06717347](https://clinicaltrials.gov/study/NCT06717347) | A Study to Evaluate Zilovertamab Vedotin (MK-2140) Combination With Rituximab Plus Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituxi… | Phase 3 | Recruiting | 1046 | Hospital Pablo Tobon Uribe ( Site 0604) · Hospital Universitario San Ignacio ( Site 0607) · IMAT S.A.S ( Site 0603) y 2 centro(s) más | 2025-01-27 – 2032-03-29 |
| [NCT01724021](https://clinicaltrials.gov/study/NCT01724021) | A Study of Participant Preference With Subcutaneous Versus Intravenous MabThera/Rituxan in Participants With CD20+ Diffuse Large B-Cell Lymphoma or CD… | Phase 3 | Completed | 743 | Montería | 2012-12 – 2015-01 |
| [NCT01200758](https://clinicaltrials.gov/study/NCT01200758) | A Study of Rituximab (MabThera) Subcutaneous (SC) Versus Rituximab (MabThera) Intravenous in Participannts With Follicular Non-Hodgkin's Lymphoma | Phase 3 | Completed | 410 | Fundacion Cardioinfantil · Centro Medico Imbanaco · Hospital Pablo Tobon Uribe y 1 centro(s) más | 2011-02-15 – 2017-10-31 |
| [NCT03560466](https://clinicaltrials.gov/study/NCT03560466) | Assessment of the Safety and Efficacy of Dupilumab in Children With Asthma (Liberty Asthma Excursion) | Phase 3 | Completed | 378 | Investigational Site Number : 1700004 · Investigational Site Number : 1700002 | 2018-06-21 – 2025-04-01 |
| [NCT04221477](https://clinicaltrials.gov/study/NCT04221477) | A Study to Evaluate the Efficacy and Safety of Obinutuzumab in Participants With ISN/RPS 2003 Class III or IV Lupus Nephritis | Phase 3 | Active Not Recruiting | 271 | Clinica De La Costa · Hospital Universitario San Ignacio · Hospital Pablo Tobon Uribe | 2020-08-10 – 2031-03-02 |
| [NCT02528214](https://clinicaltrials.gov/study/NCT02528214) | Evaluation of Dupilumab in Patients With Severe Steroid Dependent Asthma | Phase 3 | Completed | 210 | Investigational Site Number 170001 · Investigational Site Number 170006 | 2015-10-15 – 2017-11-13 |
| [NCT03407144](https://clinicaltrials.gov/study/NCT03407144) | Safety and Efficacy of Pembrolizumab (MK-3475) in Children and Young Adults With Classical Hodgkin Lymphoma (MK-3475-667/KEYNOTE-667) | Phase 2 | Active Not Recruiting | 340 | Hospital Pablo Tobon Uribe-Hematology ( Site 0565) · Organizacion Clinica Bonnadona-Prevenir S.A.S. ( Site 0529) · Instituto Nacional De Cancerologia ( Site 0566) y 1 centro(s) más | 2018-04-09 – 2027-02-12 |
| [NCT02550652](https://clinicaltrials.gov/study/NCT02550652) | A Study to Evaluate the Safety and Efficacy of Obinutuzumab Compared With Placebo in Participants With Lupus Nephritis (LN) | Phase 2 | Completed | 126 | Clinica De La Costa · Hospital Universitario San Ignacio · Riesgo De Fractura; Rheumatology y 1 centro(s) más | 2015-11-13 – 2023-08-02 |
| [NCT00423098](https://clinicaltrials.gov/study/NCT00423098) | Efficacy and Safety of Enteric-coated Mycophenolate Sodium in Combination With Two Corticosteroid Regimens for the Treatment of Lupus Nephritis Flare | Phase 2 | Completed | 81 | Novartis | 2007-02 – 2009-11 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 9 registros; la tabla muestra 9, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-prednisolone-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19912759 | PRED-F® SUSPENSION OFTALMICA. | SUSPENSION OFTALMICA | PREDNISOLONA | Vigente |
| 19936154 | PREFOX-T® | SUSPENSION OFTALMICA | PREDNISOLONA Y MIDRI TICOS | Vigente |
| 19953438 | PREDNISOLONA 5 MG TABLETAS | TABLETA | PREDNISOLONA | Vigente |
| 19982087 | TQ CORTIOFTAL 1% SUSPENSION OFTALMICA | SUSPENSION OFTALMICA | PREDNISOLONA | Vigente |
| 19984620 | CORTIOFTAL- F SUSPENSIONOFTALMICA ESTERIL | SUSPENSION OFTALMICA | FENILEFRINA COMBINACIONES | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-prednisolone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Prednisolone los datos contienen 20 registro(s): 17 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION OFTALMICA | 7 |
| Forma farmacéutica | TABLETA | 5 |
| Forma farmacéutica | SOLUCION ORAL | 4 |
| Forma farmacéutica | JARABE | 1 |
| Titular del registro | ESPECIALIDADES OFTALMOLOGICAS S.A. | 2 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | ABBVIE INC | 1 |
| Titular del registro | PENTACOOP S.A. | 1 |
| Titular del registro | MEMPHIS PRODUCTS S.A. | 1 |
| Titular del registro | BASS FARMACEUTICA S.A. | 1 |
| Titular del registro | otros 9 valor(es) | 9 |
| Descripción ATC | PREDNISOLONA | 14 |
| Descripción ATC | FENILEFRINA COMBINACIONES | 2 |
| Descripción ATC | PREDNISOLONA Y MIDRI TICOS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 17 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-prednisolone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento TxGNN asocia la prednisolona con contraindicación en hipertensión, epilepsia, hiperglucemia, insuficiencia cardíaca congestiva, queratitis por herpes simple, sarampión, porfiria, hipopituitarismo y deficiencia de hormona de crecimiento, entre otras. Estos datos requieren confirmación con el prospecto.
- **Interacciones farmacológicas**: se identificaron interacciones farmacológicas con el receptor de glucocorticoides (NR3C1) y el receptor de mineralocorticoides (NR3C2); corresponden a los blancos farmacológicos, no a interacciones con otros medicamentos.
- La literatura recuperada señala recaídas tras suspender el tratamiento y efectos adversos sistémicos con los pulsos de corticosteroides.

<!-- review:begin co-lic-20261105-prednisolone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros figuran como cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-prednisolone-1 -->

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ECA controlado con placebo, varias revisiones sistemáticas y revisiones sobre pulsos de corticosteroides en alopecia areata, con una justificación mecanística sólida. Sin embargo, no hay ensayos clínicos registrados y la evidencia no ha sido verificada con textos completos.

<!-- review:begin co-lic-20261201s-prednisolone-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Sin embargo, no hay ensayos clínicos registrados, la evidencia no ha sido verificada con textos completos y no existen registros sanitarios vigentes en Colombia." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-prednisolone-1 -->

**Para avanzar se necesita:**
- Verificar con los textos completos la calidad y los resultados del ECA y de las revisiones.
- Obtener el prospecto del INVIMA con advertencias y contraindicaciones (brecha de seguridad bloqueante).
- Confirmar los datos del mecanismo de acción en DrugBank.
- Definir un régimen de dosificación y un plan de monitoreo de seguridad (presión arterial, glucemia, supresión del eje suprarrenal), con atención a poblaciones pediátricas.
- Aclarar la situación regulatoria: el medicamento está comercializado y cuenta con licencias vigentes, y evaluar la vía de acceso en Colombia.
- Evaluar la comparación con alternativas como los inhibidores de JAK, según acceso y elegibilidad.

<!-- review:begin co-lic-20261112-prednisolone-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "4 licencias vigentes" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-prednisolone-1 -->

---

*Nota sobre otras predicciones: las demás indicaciones predichas (alopecia mucinosa, efluvio telógeno, foliculitis decalvante, entre otras) tienen evidencia limitada o nula (L4–L5) y se recomienda mantenerlas en espera (Hold). El síndrome nefrótico idiopático sensible a esteroides (L1) corresponde a un estándar de atención ya establecido más que a un reposicionamiento novedoso, y gran parte de la literatura recuperada se refiere a la enfermedad resistente a esteroides, por lo que es indirecta.*

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cuatro registros figuran como cancelados" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |
| 2026-12-01 | „no existen registros vigentes“ → eliminado | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | formas orales: también jarabe y solución oral | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 17 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 9 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

