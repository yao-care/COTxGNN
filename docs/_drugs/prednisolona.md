---
layout: default
title: Prednisolona
parent: Evidencia Alta (L1-L2)
nav_order: 682
evidence_level: L1
indication_count: 9
drugbank_id: DB00860
monitor_inn: "Prednisolone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "prolapse of lacrimal gland"]
last_modified_at: 2026-12-22
description: "Prednisolona: nueva indicación predicha, Alopecia areata (nivel de evidencia L1). Indicación original: PREDNISOLONA"
---

# Prednisolona
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **9** 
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

## Prednisolona: Alopecia areata
{: .text-alpha }

## Resumen en Una Frase

Prednisolona es un glucocorticoide sistémico y tópico oftálmico con efectos antiinflamatorios e inmunosupresores.
El modelo TxGNN predice que podría ser efectivo para **alopecia areata (alopecia areata)**,
con **0 ensayos clínicos registrados** y **20 publicaciones** que actualmente respaldan esta dirección, incluidas una red de metaanálisis, revisiones sistemáticas y un ensayo aleatorizado controlado con placebo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PREDNISOLONA; PREDNISOLONA Y MIDRI TICOS; FENILEFRINA COMBINACIONES |
| Nueva Indicación Predicha | Alopecia areata |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L1 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Prednisolona (traducción no oficial): «La prednisolona es un fármaco esteroide corticosuprarrenal sintético con propiedades predominantemente glucocorticoides. Algunas de estas propiedades reproducen las acciones fisiológicas de los glucocorticosteroides endógenos, pero otras no reflejan necesariamente ninguna de las funciones normales de las hormonas suprarrenales; solo se observan tras la administración de dosis terapéuticas elevadas del fármaco.» Texto original en inglés: "Prednisolone is a synthetic adrenocortical steroid drug with predominantly glucocorticoid properties. Some of these properties reproduce the physiological actions of endogenous glucocorticosteroids, but others do not necessarily reflect any of the adrenal hormones' normal functions; they are seen only after administration of large therapeutic doses of the drug." ([DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1), versión del 2025-06-03; consultado el 2026-12-21). Según la información conocida, la prednisolona es un glucocorticoide con efectos antiinflamatorios e inmunosupresores amplios, entre ellos la supresión de la activación de los linfocitos T y de las citocinas proinflamatorias.

La alopecia areata es una enfermedad autoinmune en la que los linfocitos T atacan el folículo piloso. Un fármaco que reduce la activación de estas células puede, de forma plausible, disminuir el ataque inmunitario sobre el folículo. Un estudio de la literatura compilada también explora la reducción del factor de necrosis tumoral alfa como posible mecanismo de los esteroides en pulsos orales.

El beneficio clínico está documentado, pero la recaída tras suspender el tratamiento y la toxicidad acumulada de los corticosteroides (aumento de peso, pérdida ósea, efectos sobre glucosa y presión arterial, supresión del eje hipotálamo-hipófisis-suprarrenal) limitan su uso prolongado.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15692475](https://pubmed.ncbi.nlm.nih.gov/15692475/) | 2005 | ECA | J Am Acad Dermatol | Prednisolona oral en pulsos frente a placebo en alopecia areata; primer estudio aleatorizado y controlado con placebo en esta indicación |
| [37870096](https://pubmed.ncbi.nlm.nih.gov/37870096/) | 2023 | Metaanálisis en red | Cochrane Database Syst Rev | Comparación de tratamientos para alopecia areata (inmunosupresores, estimulantes del crecimiento e inmunoterapia de contacto) |
| [30191561](https://pubmed.ncbi.nlm.nih.gov/30191561/) | 2019 | Revisión sistemática | Australas J Dermatol | Evaluación de la evidencia de los tratamientos sistémicos en alopecia areata, totalis y universalis |
| [37992355](https://pubmed.ncbi.nlm.nih.gov/37992355/) | 2023 | Revisión | Dermatol Pract Concept | Eficacia, recaídas y efectos adversos de los pulsos de corticosteroides |
| [36461625](https://pubmed.ncbi.nlm.nih.gov/36461625/) | 2023 | Revisión | Pediatr Dermatol | Dosis y administración de pulsos de corticosteroides en niños con alopecia areata |
| [28140540](https://pubmed.ncbi.nlm.nih.gov/28140540/) | 2017 | Cohorte | J Dtsch Dermatol Ges | Corticosteroides sistémicos secuenciales en dosis alta y baja en alopecia areata infantil grave; la recaída tras suspender es frecuente |
| [21572877](https://pubmed.ncbi.nlm.nih.gov/21572877/) | 2009 | Estudio clínico | Dermatoendocrinology | Pulsos de prednisolona en dosis media; eficaz en etapas tempranas, con efectos adversos que pueden obligar a suspender |
| [26179196](https://pubmed.ncbi.nlm.nih.gov/26179196/) | 2015 | Seguimiento a largo plazo | Dermatol Ther | Pulsos orales combinados con corticosteroide tópico en 65 niños y adolescentes con alopecia areata grave |
| [32779249](https://pubmed.ncbi.nlm.nih.gov/32779249/) | 2020 | Estudio retrospectivo | J Eur Acad Dermatol Venereol | Tasas de continuación de azatioprina, metotrexato y ciclosporina como ahorradores de esteroides en 138 pacientes |
| [30294905](https://pubmed.ncbi.nlm.nih.gov/30294905/) | 2019 | Estudio de mecanismo | J Cosmet Dermatol | Cambios del TNF-α sérico y tisular como posible mecanismo de los pulsos orales de esteroides |

<!-- review:begin co-lt-20261225-prednisolona-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Prednisolona como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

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

<!-- review:end co-lt-20261225-prednisolona-1 -->

## Información de Mercado en Colombia

Se listan hasta 5 de al menos 20 registros sanitarios; la lista puede ser parcial.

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

<!-- review:begin co-lf-20261225-prednisolona-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Prednisolona los datos contienen 20 registro(s): 17 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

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

<!-- review:end co-lf-20261225-prednisolona-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como referencia de la literatura compilada, el uso sistémico prolongado de corticosteroides se asocia con aumento de peso, pérdida ósea, alteraciones de glucosa y presión arterial, y supresión del eje hipotálamo-hipófisis-suprarrenal.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo aleatorizado controlado con placebo, un metaanálisis en red y varias revisiones sobre corticosteroides en alopecia areata, con un mecanismo inmunológico plausible. Sin embargo, no hay ensayos clínicos registrados, se describen recaídas tras la suspensión y la toxicidad acumulada limita el uso prolongado.

**Para avanzar se necesita:**
- Datos de advertencias y contraindicaciones del prospecto de INVIMA
- Datos detallados del mecanismo de acción (MOA)
- Ensayos clínicos recientes y bien diseñados que comparen la prednisolona con alternativas actuales (por ejemplo, inhibidores de JAK)
- Plan de dosificación y monitoreo de seguridad, con estrategia para limitar la exposición prolongada y manejar las recaídas

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 17 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 9 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

