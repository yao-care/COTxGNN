---
layout: default
title: Ciclesonida
parent: Solo Predicción del Modelo (L5)
nav_order: 184
evidence_level: L5
indication_count: 5
drugbank_id: DB01410
monitor_inn: "Ciclesonide"
predicted_indications: ["atopic eczema", "2-hydroxyethyl methacrylate sensitization", "dermatitis, atopic", "bronchitis", "contact dermatitis"]
last_modified_at: 2026-12-22
description: "Ciclesonida: nueva indicación predicha, eccema atópico (atopic eczema) (nivel de evidencia L5). Indicación original: CICLESONIDA"
---

# Ciclesonida
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Ciclesonida: eccema atópico (atopic eczema)
{: .text-alpha }

## Resumen en Una Frase

Ciclesonida es un corticosteroide inhalado que actúa como profármaco: se activa por esterasas a des-ciclesonida, un agonista del receptor de glucocorticoides con actividad antiinflamatoria.
El modelo TxGNN predice que podría ser efectivo para **eccema atópico (atopic eczema)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección específica; se trata solo de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CICLESONIDA |
| Nueva Indicación Predicha | eccema atópico (atopic eczema) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Ciclesonida es un corticosteroide inhalado. Se activa mediante esterasas a des-ciclesonida, que se une al receptor de glucocorticoides y suprime vías inflamatorias. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que esta explicación se basa en el conocimiento general de la clase.

Los corticosteroides tópicos y sistémicos son un tratamiento establecido para el eccema atópico, de modo que la plausibilidad biológica existe: la supresión mediada por el receptor de glucocorticoides de las vías inflamatorias de tipo 2 y otras es coherente con la fisiopatología de la enfermedad.

Sin embargo, el puntaje alto (0,9996) es una predicción computacional, probablemente influida por la pertenencia al grupo de los corticosteroides, y no constituye evidencia clínica. Tampoco hay datos sobre compatibilidad de vía de administración: ciclesonida se comercializa localmente como solución para inhalación, y el eccema atópico se trata habitualmente por vía tópica o sistémica. Existe además otra entrada del modelo, «dermatitis, atopic», que corresponde a la misma enfermedad con distinta nomenclatura.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lt-20261225-ciclesonida-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ciclesonida como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01333800](https://clinicaltrials.gov/study/NCT01333800) | Cost-effectiveness Study of Beclomethasone Versus Ciclesonide as Controller Medications in Pediatric Asthma | Phase 4 | Completed | 94 | Hospital San Rafael | 2010-07 – 2010-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ciclesonida-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20137070 | CICLOVENT® 160 MCG | SOLUCION PARA INHALACION | CICLESONIDA | Vigente |
| 20137073 | CICLOVENT® 80 MCG | SOLUCION PARA INHALACION | CICLESONIDA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-ciclesonida-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ciclesonida los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION PARA INHALACION | 2 |
| Titular del registro | CIPLA LTD | 2 |
| Descripción ATC | CICLESONIDA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ciclesonida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para eccema atópico carece de ensayos clínicos y de literatura específica con ciclesonida (nivel L5). El puntaje alto del modelo no sustituye la evidencia clínica, y la forma farmacéutica disponible localmente (inhalación) no corresponde a la vía habitual para esta enfermedad.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de la información de seguridad del prospecto de INVIMA (advertencias y contraindicaciones)
- Búsqueda de estudios preclínicos o clínicos de ciclesonida en eccema atópico
- Evaluación de la viabilidad de una formulación y vía de administración adecuadas para uso dermatológico
- Revisión de la señal de reactividad cruzada entre corticosteroides descrita en un reporte de caso (PMID 22957490)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

