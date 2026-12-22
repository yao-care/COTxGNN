---
layout: default
title: Cianocobalamina
parent: Solo Predicción del Modelo (L5)
nav_order: 183
evidence_level: L5
indication_count: 1
drugbank_id: DB00115
monitor_inn: "Cyanocobalamin"
predicted_indications: ["biotin metabolic disease"]
last_modified_at: 2026-12-23
description: "Cianocobalamina: nueva indicación predicha, Enfermedad del metabolismo de la biotina (biotin metabolic disease) (nivel de evidencia L5). Indicación original: TIAMINA (VIT B1)"
---

# Cianocobalamina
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

## Cianocobalamina: Enfermedad del metabolismo de la biotina (biotin metabolic disease)
{: .text-alpha }

## Resumen en Una Frase

La cianocobalamina es una forma de vitamina B12.
El modelo TxGNN predice que podría ser útil en la **enfermedad del metabolismo de la biotina (biotin metabolic disease)**.
Los datos recopilados para este informe no incluyen **ningún ensayo clínico ni publicación** que respalde esta dirección, por lo que se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TIAMINA (VIT B1); COMBINACIONES; MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES; COMPLEJO B; CIANOCOBALAMINA; HIERRO-MULTIVITAMINAS Y ACIDO FOLICO; CIANOCOBALAMINA COMBINACIONES; MULTIVITAMINAS Y ELEMENTOS TRAZA |
| Nueva Indicación Predicha | Enfermedad del metabolismo de la biotina (biotin metabolic disease) |
| Puntaje de Predicción TxGNN | 0.9960 |
| Nivel de Evidencia | L5 (solo predicción del modelo) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 13) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Con la información disponible, la predicción **no tiene un sustento mecanístico directo**. Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cianocobalamina (traducción no oficial): «FARMACOLOGÍA CLÍNICA La vitamina B12 es esencial para el crecimiento, la reproducción celular, la hematopoyesis y la síntesis de nucleoproteínas y de mielina.» Texto original en inglés: "CLINICAL PHAMRACOLOGY Vitamin B12 is essential to growth, cell reproduction, hematopoiesis, and nucleoprotein and myelin synthesis." ([DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d), versión del 2025-12-08; consultado el 2026-12-22).

La cianocobalamina se convierte en los cofactores de dos enzimas: la metionina sintasa y la metilmalonil-CoA mutasa. Los trastornos del metabolismo de la biotina, como la deficiencia de biotinidasa o de holocarboxilasa sintetasa, impiden en cambio la activación de las carboxilasas que dependen de la biotina. La vitamina B12 no restablece el reciclaje de la biotina ni la unión de esta a las carboxilasas.

La conexión más cercana está en una misma vía metabólica. La propionil-CoA carboxilasa, que depende de la biotina, actúa antes que la metilmalonil-CoA mutasa, que depende de la cobalamina. No cabe esperar que aportar cobalamina en un paso posterior corrija un bloqueo anterior.

El puntaje alto del modelo podría reflejar la cercanía entre las vitaminas del complejo B y las acidemias orgánicas. Esto es una inferencia y no constituye evidencia de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados en los datos recopilados para este informe.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible en los datos recopilados para este informe.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19933859 | B-VITPLUS | SOLUCION INYECTABLE | TIAMINA (VIT B1) | Vigente |
| 19935632 | B-VIT HT | SOLUCION INYECTABLE | TIAMINA (VIT B1) | Vigente |
| 19939451 | MULTI-12/K1 PEDIATRICO | SOLUCION INYECTABLE | COMBINACIONES | Vigente |
| 19940150 | PEDIAVIT ZINC | SOLUCION ORAL | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | Vigente |
| 19960586 | NATELE® EASYGELS | CAPSULA BLANDA | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni publicaciones que respalden el uso de cianocobalamina en esta enfermedad, y el mecanismo conocido no sugiere que pueda corregir el defecto de la biotina. El puntaje del modelo, por sí solo, no justifica avanzar, y la vitamina B12 no debe considerarse un sustituto del tratamiento con biotina.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto aprobado por INVIMA para conocer advertencias y contraindicaciones. Sin esto no se puede iniciar la revisión de seguridad.
- Obtener datos detallados del mecanismo de acción (por ejemplo, de DrugBank).
- Hacer una búsqueda dirigida de literatura y de registros de ensayos sobre vitamina B12 en trastornos del metabolismo de la biotina.
- Consultar a un especialista en errores innatos del metabolismo para valorar si la hipótesis tiene plausibilidad biológica.
- Si aparece un fundamento plausible, buscar o generar evidencia preclínica y definir la vía de administración y la forma farmacéutica adecuadas.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

