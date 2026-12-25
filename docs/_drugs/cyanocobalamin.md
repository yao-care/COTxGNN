---
layout: default
title: Cyanocobalamin
parent: Solo Predicción del Modelo (L5)
nav_order: 182
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-23
description: "Cyanocobalamin: nueva indicación predicha, Enfermedad metabólica de la biotina (nivel de evidencia L5). Indicación original: Multivitaminas y otros minerales, incluidas combinaciones"
monitor_inn: "Cyanocobalamin"
predicted_indications: ["biotin metabolic disease"]
---

# Cyanocobalamin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Cianocobalamina: De Multivitamínicos / Complejo B a Enfermedad Metabólica de la Biotina
{: .text-alpha }

## Resumen en Una Frase

La cianocobalamina (vitamina B12) figura en los datos del INVIMA en Colombia dentro de productos multivitamínicos y de complejo B (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia).
El modelo TxGNN predice que podría ser efectiva para la **enfermedad metabólica de la biotina**,
pero actualmente no hay ensayos clínicos registrados y solo hay **1 publicación** de carácter general (una revisión sobre producción biotecnológica de vitaminas), por lo que la evidencia es únicamente computacional.

<!-- review:begin co-lic-20261201p-cyanocobalamin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "La cianocobalamina (vitamina B12) se comercializó en Colombia dentro de productos multivitamínicos y de complejo B." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201p-cyanocobalamin-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Multivitaminas y otros minerales, incluidas combinaciones |
| Nueva Indicación Predicha | Enfermedad metabólica de la biotina |
| Puntaje de Predicción TxGNN | 0.9960 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cyanocobalamin (traducción no oficial): «FARMACOLOGÍA CLÍNICA La vitamina B12 es esencial para el crecimiento, la reproducción celular, la hematopoyesis y la síntesis de nucleoproteínas y de mielina.» Texto original en inglés: "CLINICAL PHAMRACOLOGY Vitamin B12 is essential to growth, cell reproduction, hematopoiesis, and nucleoprotein and myelin synthesis." ([DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d), versión del 2025-12-08; consultado el 2026-11-19). Según la información conocida, la cianocobalamina es una forma de vitamina B12, cofactor de la metionina sintasa y de la metilmalonil-CoA mutasa. Su uso se ha dado en productos multivitamínicos y de complejo B.

La biotina, por su parte, es cofactor de carboxilasas (como la propionil-CoA carboxilasa y la piruvato carboxilasa). Ambas vitaminas participan en rutas relacionadas, como el metabolismo del propionato y del metilmalonato. Sin embargo, la puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Sin embargo, esta relación es una inferencia computacional por cercanía de rutas y no está validada clínicamente. La vitamina B12 no corrige la deficiencia de biotinidasa ni la de holocarboxilasa sintetasa, cuyo tratamiento estándar es la suplementación con biotina. Por ello, la plausibilidad mecanística es limitada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [1368195](https://pubmed.ncbi.nlm.nih.gov/1368195/) | 1992 | Revisión | Journal of Chemical Technology and Biotechnology | Revisión sobre la producción biotecnológica de vitaminas, coenzimas y bioquímicos relacionados; no evalúa eficacia clínica en enfermedad metabólica de la biotina |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19908281 | SUPRAVITAL | CAPSULA BLANDA | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | Vigente |
| 19933859 | B-VITPLUS | SOLUCION INYECTABLE | TIAMINA (VIT B1) | Vigente |
| 19935632 | B-VIT HT | SOLUCION INYECTABLE | TIAMINA (VIT B1) | Vigente |
| 19939451 | MULTI-12/K1 PEDIATRICO | SOLUCION INYECTABLE | COMBINACIONES | Vigente |
| 19940150 | PEDIAVIT ZINC | SOLUCION ORAL | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-cyanocobalamin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Cyanocobalamin los datos contienen 20 registro(s): 18 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 7 |
| Forma farmacéutica | CAPSULA BLANDA | 5 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Forma farmacéutica | CÁPSULA BLANDA DE GELATINA CON CUBIERTA ENTÉRICA | 1 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Forma farmacéutica | INYECTABLES | 1 |
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | PROCAPS S.A. | 8 |
| Titular del registro | COLOMBIANA DE SUMINISTROS MEDICOS HOSPITALARIOS LTDA - COLMED LTDA | 1 |
| Titular del registro | SANDOZ CANADA INC. | 1 |
| Titular del registro | BAYER A.G. | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Titular del registro | LABORATORIOS ECAR S.A. | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | 3 |
| Descripción ATC | TIAMINA (VIT B1) | 3 |
| Descripción ATC | MULTIVITAMINAS MAS HIERRO | 3 |
| Descripción ATC | MULTIVITAMINAS Y ELEMENTOS TRAZA | 2 |
| Descripción ATC | otros 5 valor(es) | 7 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 18 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-cyanocobalamin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total. Entre las analizadas, la mayoría son de nivel **menor**, principalmente con antiácidos y reductores de la acidez gástrica (famotidina, ranitidina, cimetidina, nizatidina, omeprazol, esomeprazol, lansoprazol, dexlansoprazol, pantoprazol, rabeprazol), además de cloruro de potasio. Otras interacciones tienen nivel no clasificado, entre ellas metformina, glimepirida, acarbosa, rosiglitazona, morfina, mesalazina, doxiciclina y sucralfato.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (puntaje alto, pero sin ensayos clínicos y con una única revisión general sin relación directa). Además, el tratamiento estándar de los trastornos del metabolismo de la biotina es la biotina misma.

<!-- review:begin co-lic-20261105-cyanocobalamin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el tratamiento estándar de los trastornos del metabolismo de la biotina es la biotina misma, y no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-cyanocobalamin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la cianocobalamina que sustenten el vínculo con el metabolismo de la biotina
- Revisión sistemática de literatura específica sobre vitamina B12 y trastornos del metabolismo de la biotina
- Prospecto con advertencias y contraindicaciones (INVIMA u otra fuente)
- Verificación de la situación regulatoria actual
- Evaluación de compatibilidad de vías de administración

<!-- review:begin co-lic-20261105-cyanocobalamin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificación de la situación regulatoria actual, dado que ambos registros están cancelados" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-cyanocobalamin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y no hay registros sanitarios vigentes en Colombia" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que ambos registros están cancelados" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d) |
| 2026-12-01 | „se comercializó“ → figura en los datos del INVIMA; estado en el Resumen rápido y la tabla | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 18 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

