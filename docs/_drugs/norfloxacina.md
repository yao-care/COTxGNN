---
layout: default
title: Norfloxacina
parent: Solo Predicción del Modelo (L5)
nav_order: 613
evidence_level: L5
indication_count: 10
drugbank_id: DB01059
monitor_inn: "Norfloxacin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "punctate epithelial keratoconjunctivitis", "premalignant hematological system disease", "diffuse scleroderma", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-12-22
description: "Norfloxacina: nueva indicación predicha, hiperamilasemia (hyperamylasemia) (nivel de evidencia L5). Indicación original: NORFLOXACINA"
---

# Norfloxacina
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

## Norfloxacina: hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumen en Una Frase

Norfloxacina es un antibacteriano de la clase de las fluoroquinolonas que cuenta con registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser útil para **hiperamilasemia (hyperamylasemia)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | NORFLOXACINA; NORFLOXACINO |
| Nueva Indicación Predicha | hiperamilasemia (hyperamylasemia) |
| Puntaje de Predicción TxGNN | 0.9970 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 11 de 12) |
| Número de Registros Sanitarios | 12 (vigentes: 11) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Norfloxacina es (traducción no oficial): «Inhibidor de la topoisomerasa IV; inhibidor de la ADN girasa bacteriana». Texto original en inglés: "Topoisomerase IV inhibitor; Bacterial DNA gyrase inhibitor" ([ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9), CC BY-SA 3.0; consultado el 2026-12-21). Según el conocimiento general, norfloxacina es una fluoroquinolona que inhibe la ADN girasa y la topoisomerasa IV bacterianas, lo que explica su actividad antibacteriana.

La hiperamilasemia es un hallazgo de laboratorio (elevación de la amilasa en sangre) cuyas causas son no infecciosas: pancreatitis, enfermedad de las glándulas salivales o insuficiencia renal. Un inhibidor bacteriano de la ADN girasa no actúa sobre ninguna de estas causas.

Por lo tanto, **no se identificó un vínculo mecanístico plausible**. El puntaje alto del modelo refleja una asociación calculada a partir de relaciones entre datos, sin respaldo clínico ni bibliográfico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

Los datos compilados registran 12 registros sanitarios de norfloxacina como único principio activo: 11 vigentes y 1 sin comercializar.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19942965 | UROTRIN® 400 MG TABLETAS. | TABLETA RECUBIERTA | NORFLOXACINA | Vigente |
| 19959981 | FLOXFAR® 400 MG TABLETAS | TABLETA RECUBIERTA | NORFLOXACINA | Vigente |
| 19959983 | NORFLOXACINO 400 MG TABLETA | TABLETA RECUBIERTA | NORFLOXACINA | Vigente |
| 19983228 | NORAFLOX® 400MG TABLETAS | TABLETA | NORFLOXACINA | Vigente |
| 20003506 | S-ORIPOL® NF 400 MG | CAPSULA DURA | NORFLOXACINA | Vigente |

Se muestran 5 de 12 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-norfloxacina-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Norfloxacina los datos contienen 12 registro(s): 11 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 6 |
| Forma farmacéutica | TABLETA | 2 |
| Forma farmacéutica | CAPSULA DURA | 2 |
| Forma farmacéutica | TABLETA CUBIERTA (GRAGEA) | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICA S.A. | 1 |
| Titular del registro | FARMACOOP | 1 |
| Titular del registro | PENTACOOP S.A.. | 1 |
| Titular del registro | LABORATORIOS BEST S.A. | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 1 |
| Titular del registro | LABORATORIO PROFESIONAL FARMACEUTICO S.A.S. - LABORATORIOS LAPROFF S.A.S. | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | NORFLOXACINA | 10 |
| Descripción ATC | NORFLOXACINO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 11 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-norfloxacina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni literatura que estudien norfloxacina en hiperamilasemia, y no se identificó un mecanismo plausible. La predicción es solo computacional (nivel L5).

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de INVIMA
- Evidencia clínica o preclínica que estudie directamente la hiperamilasemia antes de reconsiderar la decisión

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 11 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

