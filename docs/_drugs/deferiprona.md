---
layout: default
title: Deferiprona
parent: Solo Predicción del Modelo (L5)
nav_order: 255
evidence_level: L5
indication_count: 8
drugbank_id: DB08826
monitor_inn: "Deferiprone"
predicted_indications: ["hepatic porphyria", "early-onset familial noncirrhotic portal hypertension", "idiopathic copper-associated cirrhosis", "hepatopulmonary syndrome", "primitive portal vein thrombosis", "hepatoportal sclerosis", "pyruvate kinase deficiency of red cells", "pyropoikilocytosis, hereditary"]
last_modified_at: 2026-12-22
description: "Deferiprona: nueva indicación predicha, porfiria hepática (hepatic porphyria) (nivel de evidencia L5). Indicación original: DEFERIPRONA"
---

# Deferiprona
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Deferiprona: porfiria hepática (hepatic porphyria)
{: .text-alpha }

## Resumen en Una Frase

Deferiprona es un quelante oral de hierro que actualmente cuenta con un registro sanitario vigente en Colombia.
El modelo TxGNN predice que podría ser efectivo para **porfiria hepática (hepatic porphyria)**,
con **0 ensayos clínicos** y **2 publicaciones preclínicas** (modelos murinos) que respaldan indirectamente esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | DEFERIPRONA |
| Nueva Indicación Predicha | porfiria hepática (hepatic porphyria) |
| Puntaje de Predicción TxGNN | 0.9920 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Deferiprona es un quelante oral de hierro. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Deferiprona (traducción no oficial): «La deferiprona es un agente quelante con afinidad por los iones férricos (hierro III). La deferiprona se une a los iones férricos para formar complejos neutros 3:1 (deferiprona:hierro) que son estables a pH fisiológico.» Texto original en inglés: "Deferiprone is a chelating agent with an affinity for ferric ions (iron III). Deferiprone binds with ferric ions to form neutral 3:1 (deferiprone:iron) complexes that are stable at physiological pH." ([DailyMed: Ferriprox (deferiprone) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=946718ff-df43-1baa-74d1-e5bcfbe8ad86), versión del 2026-01-28; consultado el 2026-12-21).

En las porfirias, el hierro participa en la patogenia: en modelos de porfiria cutánea tardía, la sobrecarga de hierro hepático agrava la uroporfiria, y la disponibilidad de hierro influye en el flujo de la síntesis del hemo. Por ello, reducir el hierro disponible es un mecanismo biológicamente plausible.

Los dos estudios disponibles son preclínicos: uno en un modelo murino de porfiria cutánea tardía, donde la quelación con deferiprona se comparó con dietas deficientes en hierro, y otro en un modelo de porfiria eritropoyética congénita, donde la quelación de hierro mejoró la hemólisis y la fotosensibilidad. Ninguno estudia directamente la porfiria hepática en humanos, por lo que el vínculo no está confirmado clínicamente.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [32678895](https://pubmed.ncbi.nlm.nih.gov/32678895/) | 2020 | Preclínico (modelo animal) | Blood | La quelación de hierro corrigió la anemia hemolítica y la fotosensibilidad cutánea en un modelo de porfiria eritropoyética congénita |
| [17854053](https://pubmed.ncbi.nlm.nih.gov/17854053/) | 2007 | Preclínico (modelo murino) | Hepatology | En ratones Hfe-/- con modelo de porfiria cutánea tardía, se comparó la quelación con deferiprona frente a dietas deficientes en hierro sobre la acumulación hepática de uroporfirina |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20218402 | IROFIN® 500 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | DEFERIPRONA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-deferiprona-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Deferiprona los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | ZONEPHARMA S.A.S. | 1 |
| Descripción ATC | DEFERIPRONA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-deferiprona-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto en TxGNN y un mecanismo plausible relacionado con el hierro, pero los estudios disponibles son solo preclínicos y ninguno aborda directamente la porfiria hepática en humanos, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Estudios clínicos o series de casos en pacientes con porfiria hepática
- Datos del mecanismo de acción desde fuentes como DrugBank
- Advertencias, contraindicaciones e interacciones del prospecto de INVIMA, que aún no se han analizado
- Evaluación de seguridad (en particular, vigilancia hematológica) antes de cualquier consideración de uso en esta población

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ferriprox (deferiprone) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=946718ff-df43-1baa-74d1-e5bcfbe8ad86) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ferriprox (deferiprone) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=946718ff-df43-1baa-74d1-e5bcfbe8ad86) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

