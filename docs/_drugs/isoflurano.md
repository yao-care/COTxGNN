---
layout: default
title: Isoflurano
parent: Solo Predicción del Modelo (L5)
nav_order: 461
evidence_level: L5
indication_count: 7
drugbank_id: DB00753
monitor_inn: "Isoflurane"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "manic bipolar affective disorder", "trichotillomania", "dysthymic disorder", "nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder"]
last_modified_at: 2026-12-22
description: "Isoflurano: nueva indicación predicha, Angina de Prinzmetal (Prinzmetal angina) (nivel de evidencia L5). Indicación original: ISOFLURANO"
---

# Isoflurano
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Isoflurano: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumen en Una Frase

Isoflurano es un anestésico general inhalatorio que cuenta con registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para **Angina de Prinzmetal (Prinzmetal angina)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ISOFLURANO |
| Nueva Indicación Predicha | Angina de Prinzmetal (Prinzmetal angina) |
| Puntaje de Predicción TxGNN | 0.9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Isoflurano es (traducción no oficial): «Modulador positivo del receptor de glicina (alfa-1/beta); modulador alostérico positivo del receptor GABA-A, canal aniónico; activador del miembro 10 de la subfamilia K de canales de potasio; activador del miembro 18 de la subfamilia K de canales de potasio». Texto original en inglés: "Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener" ([ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, isoflurano es un anestésico volátil que deprime el sistema nervioso central y actúa sobre el músculo liso vascular.

Una posible vía, aún no comprobada, sería la vasodilatación por efecto de los anestésicos volátiles sobre el manejo del calcio en el músculo liso vascular. Esto tendría relación conceptual con el vasoespasmo coronario que caracteriza a la angina de Prinzmetal.

Sin embargo, isoflurano también produce vasodilatación coronaria y se ha debatido el fenómeno de "robo coronario", por lo que el riesgo cardíaco es una preocupación y no un beneficio. Con los datos compilados para este informe no es posible establecer una justificación clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 201174 | ISOFLURANO | SOLUCION PARA INHALACION | ISOFLURANO | Vigente |
| 20057530 | TERRELL® | SOLUCION PARA INHALACION | ISOFLURANO | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-isoflurano-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Isoflurano los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION PARA INHALACION | 2 |
| Titular del registro | BAXTER HEALTHCARE CORPORATION | 1 |
| Titular del registro | PIRAMAL CRITICAL CARE. INC. | 1 |
| Descripción ATC | ISOFLURANO | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-isoflurano-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo, sin ensayos clínicos ni literatura sobre esta enfermedad (nivel L5). Además, el perfil farmacológico del isoflurano sobre la circulación coronaria genera dudas de seguridad en lugar de respaldar un beneficio.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de INVIMA
- Estudios preclínicos que evalúen el efecto sobre el vasoespasmo coronario
- Evaluación del riesgo cardíaco (robo coronario) antes de considerar cualquier estudio clínico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

