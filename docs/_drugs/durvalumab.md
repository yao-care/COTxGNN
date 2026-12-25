---
layout: default
title: Durvalumab
parent: Solo Predicción del Modelo (L5)
nav_order: 242
evidence_level: L5
indication_count: 6
monitor_inn: "DURVALUMAB"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Durvalumab: nueva indicación predicha, Adenocarcinoma del ligamento uterino (nivel de evidencia L5). Indicación original: Sin indicación detallada en la licencia"
---

# Durvalumab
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

## Durvalumab: De la indicación registrada en INVIMA a Adenocarcinoma del ligamento uterino
{: .text-alpha }

## Resumen en Una Frase

Durvalumab es un anticuerpo monoclonal que aparece en los datos del INVIMA como Imfinzi®; en la licencia local solo figura el nombre del principio activo como texto de indicación, por lo que no se dispone de una indicación aprobada detallada.
El modelo TxGNN predice que podría ser efectivo para **adenocarcinoma del ligamento uterino**, pero no hay ningún ensayo clínico ni publicación que respalde directamente esta predicción.
La enfermedad con más evidencia entre las predichas es el **carcinoma endocervical** (1 ensayo clínico de Fase 1 y 2 publicaciones relacionadas de forma indirecta).

<!-- review:begin co-lic-20261201s-durvalumab-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Durvalumab es un anticuerpo monoclonal comercializado en Colombia como Imfinzi®; en la licencia local solo figura el nombre del principio activo como texto de indicación, por lo que no se dispone de una indicación aprobada detallada." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-durvalumab-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Sin indicación detallada en la licencia (el texto registrado solo dice "DURVALUMAB") |
| Nueva Indicación Predicha | Adenocarcinoma del ligamento uterino |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Durvalumab (traducción no oficial): «La expresión del ligando 1 de muerte celular programada (PD-L1) puede ser inducida por señales inflamatorias (p. ej., IFN-gamma), y el PD-L1 puede expresarse tanto en las células tumorales como en las células inmunitarias asociadas al tumor en el microentorno tumoral. El PD-L1 bloquea la función y la activación de los linfocitos T mediante su interacción con PD-1 y CD80 (B7.1). […] El durvalumab es un anticuerpo monoclonal humano de tipo inmunoglobulina G1 kappa (IgG1κ) que se une al PD-L1 y bloquea la interacción del PD-L1 con PD-1 y CD80 (B7.1).» Texto original en inglés: "Expression of programmed cell death ligand-1 (PD-L1) can be induced by inflammatory signals (e.g., IFN-gamma) and can be expressed on both tumor cells and tumor-associated immune cells in the tumor microenvironment. PD-L1 blocks T-cell function and activation through interaction with PD-1 and CD80 (B7.1). […] Durvalumab is a human immunoglobulin G1 kappa (IgG1κ) monoclonal antibody that binds to PD-L1 and blocks the interaction of PD-L1 with PD-1 and CD80 (B7.1)." ([DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3), versión del 2026-08-31; consultado el 2026-11-19). Según la información conocida, durvalumab es un inhibidor de PD-L1 (un anticuerpo que bloquea el punto de control inmunitario y permite que los linfocitos T reconozcan las células tumorales), y su uso se ubica en el campo de la inmunoterapia oncológica.

El puntaje del modelo TxGNN (aprendizaje profundo) es muy alto (0.9992), pero proviene del modelo y puede reflejar similitudes que este aprendió entre enfermedades relacionadas, como otros adenocarcinomas ginecológicos, y no evidencia biológica. Una justificación mecanística solo sería plausible si los tumores expresan PD-L1 o presentan inestabilidad de microsatélites (MSI-H/dMMR), algo que no ha sido verificado.

Para esta indicación específica no hay ensayos ni literatura. Por ello, la predicción debe considerarse una hipótesis de partida.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para adenocarcinoma del ligamento uterino.

A modo de contexto, para otra enfermedad predicha (carcinoma endocervical, posición 2) existe un ensayo de Fase 1; no estudia directamente la indicación principal de este informe:

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03452332](https://clinicaltrials.gov/study/NCT03452332) | Fase 1 | Completado | 20 | Radioterapia hipofraccionada con durvalumab y tremelimumab en cáncer cervical, vaginal o vulvar recurrente o metastásico. Apoya factibilidad y seguridad, no eficacia. |

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para adenocarcinoma del ligamento uterino.

Literatura de contexto asociada a la enfermedad en posición 2 (carcinoma endocervical), sin relación directa con la indicación principal:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [37467967](https://pubmed.ncbi.nlm.nih.gov/37467967/) | 2023 | Revisión | Biomedical Journal | Carcinoma neuroendocrino de células pequeñas del cuello uterino: tumor raro y agresivo asociado a VPH; la evidencia se limita a series y reportes de casos. |
| [42518016](https://pubmed.ncbi.nlm.nih.gov/42518016/) | 2026 | Ensayo clínico no aleatorizado | Oncology and Therapy | Ceralasertib más durvalumab en pacientes chinos con tumores sólidos avanzados (Fase 1): evalúa seguridad, farmacocinética y actividad antitumoral. |

<!-- review:begin co-lt-20261225-durvalumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Durvalumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05221840](https://clinicaltrials.gov/study/NCT05221840) | A Global Study to Assess the Effects of Durvalumab With Oleclumab or Durvalumab With Monalizumab Following Concurrent Chemoradiation in Patients With… | Phase 3 | Active Not Recruiting | 1051 | Research Site | 2022-02-07 – 2030-07-02 |
| [NCT04269200](https://clinicaltrials.gov/study/NCT04269200) | Durvalumab With or Without Olaparib as Maintenance Therapy After First-Line Treatment of Advanced and Recurrent Endometrial Cancer | Phase 3 | Active Not Recruiting | 805 | Research Site | 2020-05-05 – 2027-04-01 |
| [NCT05170204](https://clinicaltrials.gov/study/NCT05170204) | A Study Evaluating the Efficacy and Safety of Multiple Therapies in Cohorts of Participants With Locally Advanced, Unresectable, Stage III Non-Small C… | Phase 3 | Active Not Recruiting | 68 | Fundación CTIC - Centro de Tratamiento e Investigación sobre Cáncer Luis Carlos Sarmiento Angulo · Hospital Universitario San Ignacio | 2022-11-01 – 2030-06-16 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-durvalumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20143749 | IMFINZI® 50 MG/ML CONCENTRADO PARA SOLUCIÓN PARA INFUSIÓN | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | DURVALUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunoterapia (inhibidor del punto de control PD-L1) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

<!-- review:begin co-lf-20261225-durvalumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Durvalumab los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | 1 |
| Titular del registro | ASTRAZENECA COLOMBIA S.A.S | 1 |
| Descripción ATC | DURVALUMAB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-durvalumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 81 interacciones en total. Entre las principales:
  - **Mayor**: adalimumab.
  - **Moderada**: corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida, prednisolona, prednisona, metilprednisolona, deflazacort), roflumilast, alefacept, alemtuzumab, anakinra, toxoide tetánico y vacuna contra el ántrax.
  - **Menor**: sales de zinc (acetato, gluconato, sulfato y cloruro).

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo ni publicación que estudie directamente el adenocarcinoma del ligamento uterino, por lo que el nivel de evidencia es L5 y la predicción se apoya solo en el modelo. Los estudios disponibles se refieren a otras enfermedades ginecológicas y son de fase temprana.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones) del registro INVIMA.
- Evaluación de la expresión de PD-L1 y del estado MSI-H/dMMR en este tipo de tumor.
- Revisión sistemática de la literatura y de registros de ensayos específicos para esta histología.
- Valorar si la línea de investigación con mayor soporte (carcinoma endocervical, Fase 1) merece priorizarse como pregunta de investigación.
- Plan de monitoreo de seguridad, incluyendo las interacciones con corticosteroides y adalimumab.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3) |
| 2026-12-01 | „comercializado en Colombia como Imfinzi®“ → aparece en los datos del INVIMA como Imfinzi® | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

