---
layout: default
title: Budesonida
parent: Solo Predicción del Modelo (L5)
nav_order: 135
evidence_level: L5
indication_count: 10
drugbank_id: DB01222
monitor_inn: "Budesonide"
predicted_indications: ["atopic eczema", "bronchitis", "dermatitis, atopic", "polyp of vocal cord", "polyp of middle ear", "epulis", "fibroepithelial polyp", "uterine polyp", "polyp of frontal sinus", "polyp of external auditory canal"]
last_modified_at: 2026-12-22
description: "Budesonida: nueva indicación predicha, Eccema atópico (atopic eczema) (nivel de evidencia L5). Indicación original: BUDESONIDA"
---

# Budesonida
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

## Budesonida: Eccema atópico (atopic eczema)
{: .text-alpha }

## Resumen en Una Frase

Budesonida es un glucocorticoide con actividad antiinflamatoria e inmunosupresora, comercializado en Colombia en múltiples presentaciones (inhalación, cápsulas, espuma rectal, suspensión nasal y tabletas de liberación prolongada).
El modelo TxGNN predice que podría ser efectivo para **Eccema atópico (atopic eczema)**, pero actualmente **no hay ensayos clínicos** y la literatura recuperada trata sobre alergia de contacto, formulaciones y otras enfermedades, por lo que la predicción carece de respaldo clínico directo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | BUDESONIDA; FORMOTEROL Y BUDENOSINA |
| Nueva Indicación Predicha | Eccema atópico (atopic eczema) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 20) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Budesonida (traducción no oficial): «La budesonida es un corticosteroide antiinflamatorio que presenta una potente actividad glucocorticoide y una débil actividad mineralocorticoide. En modelos estándar in vitro y en animales, la budesonida tiene una afinidad por el receptor de glucocorticoides aproximadamente 200 veces mayor y una potencia antiinflamatoria tópica 1000 veces mayor que el cortisol (ensayo de edema auricular inducido por aceite de crotón en ratas).» Texto original en inglés: "Budesonide is an anti-inflammatory corticosteroid that exhibits potent glucocorticoid activity and weak mineralocorticoid activity. In standard in vitro and animal models, budesonide has approximately a 200-fold higher affinity for the glucocorticoid receptor and a 1000-fold higher topical anti-inflammatory potency than cortisol (rat croton oil ear edema assay)." ([DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da), versión del 2026-06-10; consultado el 2026-12-21). Según la información conocida, la budesonida es un glucocorticoide que actúa sobre el receptor de glucocorticoides, suprime citocinas de tipo Th2 y reduce la actividad de los eosinófilos.

Este mecanismo antiinflamatorio es biológicamente plausible para el eccema atópico, una enfermedad inflamatoria cutánea de perfil Th2 en la que los corticosteroides tópicos son una clase de tratamiento habitual. Sin embargo, la plausibilidad es teórica: no hay estudios clínicos de budesonida en esta enfermedad dentro de los datos compilados.

Además, la literatura recuperada se concentra en alergia de contacto y sensibilización a budesonida (pruebas de parche, hipersensibilidad a corticosteroides), esofagitis eosinofílica y desarrollo de formulaciones para retención cutánea. Estos hallazgos no demuestran eficacia en eccema y, en pacientes atópicos, señalan un riesgo particular de hipersensibilidad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna publicación estudia directamente la eficacia de budesonida en eccema atópico en humanos. Las más cercanas son:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35056927](https://pubmed.ncbi.nlm.nih.gov/35056927/) | 2021 | Preclínico/Formulación | Pharmaceutics | Estrategias con ciclodextrina e hidrogeles de poloxámero para mejorar la retención cutánea de budesonida (estudio ex vivo) |
| [9496795](https://pubmed.ncbi.nlm.nih.gov/9496795/) | 1998 | Estudio abierto longitudinal | Pediatric Dermatology | Medición del crecimiento a corto plazo (knemometría) en 14 niños con dermatitis atópica tratados con budesonida tópica |
| [31705907](https://pubmed.ncbi.nlm.nih.gov/31705907/) | 2020 | Revisión | J Allergy Clin Immunol | Terapias emergentes en esofagitis eosinofílica, incluidos corticosteroides tópicos deglutidos |
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Revisión | Neuroimmunomodulation | Corticosteroides intranasales y supresión suprarrenal |
| [33931866](https://pubmed.ncbi.nlm.nih.gov/33931866/) | 2021 | Cohorte | Contact Dermatitis | Pruebas de parche con budesonida en Italia; tendencia decreciente de alergia a budesonida |
| [14616123](https://pubmed.ncbi.nlm.nih.gov/14616123/) | 2003 | Revisión | Allergy | Alergia a corticosteroides en pacientes con asma |
| [26344737](https://pubmed.ncbi.nlm.nih.gov/26344737/) | 2015 | Cohorte | Actas Dermosifiliogr | Características clínicas de pacientes alérgicos a corticosteroides según la nueva clasificación por grupos |

<!-- review:begin co-lt-20261225-budesonida-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Budesonida como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01444430](https://clinicaltrials.gov/study/NCT01444430) | A 6 Month Safety Study Comparing Symbicort With Inhaled Corticosteroid Only in Asthmatic Adults and Adolescents | Phase 3 | Completed | 12460 | Research Site | 2011-12 – 2015-10 |
| [NCT02224157](https://clinicaltrials.gov/study/NCT02224157) | A Clinical Study to Evaluate Symbicort Turbuhaler Used 'as Needed' in Adults and Adolescents With Asthma | Phase 3 | Completed | 4215 | Research Site | 2014-11-28 – 2017-08-16 |
| [NCT00419744](https://clinicaltrials.gov/study/NCT00419744) | A Comparison of SYMBICORT® pMDI With Formoterol Turbuhaler® in Subjects With COPD | Phase 3 | Completed | 1200 | Research Site | 2007-01 – 2009-08 |
| [NCT05562466](https://clinicaltrials.gov/study/NCT05562466) | A Study to Evaluate the Efficacy and Safety of QMF149 (Indacaterol Acetate/Mometasone Furoate) Versus Budesonide in Children From 6 to Less Than 12 Ye… | Phase 3 | Recruiting | 200 | Novartis Investigative Site | 2023-05-11 – 2028-05-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-budesonida-1 -->

## Información de Mercado en Colombia

La lista siguiente puede ser parcial (se registran al menos 20 registros sanitarios, todos vigentes).

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1980184 | PULMICORT® 0.5 MG / ML | SUSPENSION PARA NEBULIZACION | BUDESONIDA | Vigente |
| 19906224 | B-CORT® 200 AEROSOL | AEROSOLES | BUDESONIDA | Vigente |
| 19908024 | BUDENOFALK® 3 MG CÁPSULAS | CAPSULA DURA | BUDESONIDA | Vigente |
| 19918906 | SYMBICORT TURBUHALER (R) 160/4.5/MCG/DOSIS | POLVO PARA INHALACION | FORMOTEROL Y BUDENOSINA | Vigente |
| 19932996 | AEROVIAL® CÁPSULA DURA PARA ADMINISTRAR POR INHALADOR | CAPSULA DURA | FORMOTEROL Y BUDENOSINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-budesonida-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Budesonida los datos contienen 20 registro(s): 20 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION PARA INHALACION | 6 |
| Forma farmacéutica | AEROSOLES | 4 |
| Forma farmacéutica | POLVO PARA INHALACION | 3 |
| Forma farmacéutica | CAPSULA DURA | 2 |
| Forma farmacéutica | SOLUCION PARA INHALACION | 2 |
| Forma farmacéutica | SUSPENSION PARA NEBULIZACION | 1 |
| Forma farmacéutica | SUSPENSION NASAL | 1 |
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 1 |
| Titular del registro | ASTRAZENECA COLOMBIA S.A.S | 3 |
| Titular del registro | LABORATORIOS CHALVER DE COLOMBIA S.A.S. | 3 |
| Titular del registro | ASTRAZENECA COLOMBIA S.A.S. | 2 |
| Titular del registro | GLENMARK PHARMACEUTICALS COLOMBIA S.A.S. | 2 |
| Titular del registro | GRÜNENTHAL COLOMBIANA S.A. | 1 |
| Titular del registro | DR. FALK PHARMA GMBH | 1 |
| Titular del registro | otros 8 valor(es) | 8 |
| Descripción ATC | BUDESONIDA | 10 |
| Descripción ATC | FORMOTEROL Y BUDENOSINA | 10 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 20 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-budesonida-1 -->

## Consideraciones de Seguridad

- **Hipersensibilidad a corticosteroides:** la literatura recuperada describe alergia de contacto a budesonida y reacciones de hipersensibilidad a corticosteroides, con especial relevancia en pacientes con dermatitis atópica crónica.
- **Efectos sistémicos:** se describen supresión del eje hipotálamo-hipófiso-suprarrenal con corticosteroides intranasales y posible efecto sobre el crecimiento a corto plazo en niños con corticosteroides tópicos.

Para el resto de la información de seguridad, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje TxGNN muy alto (0,9996), pero no hay ensayos clínicos ni estudios publicados que evalúen directamente la eficacia de budesonida en eccema atópico; por ello el nivel de evidencia es L5. Además, la hipersensibilidad a budesonida es una preocupación específica en pacientes atópicos.

**Para avanzar se necesita:**
- Revisión sistemática dirigida de budesonida tópica en eccema/dermatitis atópica
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones) de los registros sanitarios locales
- Evaluación de una formulación tópica adecuada, ya que ninguna de las presentaciones registradas en Colombia es dérmica
- Ensayos clínicos controlados que midan eficacia y seguridad cutánea y sistémica

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 20 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

