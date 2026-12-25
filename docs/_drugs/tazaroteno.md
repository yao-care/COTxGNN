---
layout: default
title: Tazaroteno
parent: Solo Predicción del Modelo (L5)
nav_order: 788
evidence_level: L5
indication_count: 3
drugbank_id: DB00799
monitor_inn: "Tazarotene"
predicted_indications: ["seborrheic dermatitis", "seborrheic keratosis", "vulvar inverted follicular keratosis"]
last_modified_at: 2026-12-22
description: "Tazaroteno: nueva indicación predicha, Dermatitis seborreica (seborrheic dermatitis) (nivel de evidencia L5). Indicación original: TAZAROTENO"
---

# Tazaroteno
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Tazaroteno: Dermatitis seborreica (seborrheic dermatitis)
{: .text-alpha }

## Resumen en Una Frase

Tazaroteno es un retinoide de uso tópico que se comercializa en Colombia en forma de gel.
El modelo TxGNN predice que podría ser efectivo para **Dermatitis seborreica (seborrheic dermatitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados para este informe que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TAZAROTENO |
| Nueva Indicación Predicha | Dermatitis seborreica (seborrheic dermatitis) |
| Puntaje de Predicción TxGNN | 0.9979 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tazaroteno (traducción no oficial): «El tazaroteno es un profármaco retinoide que se convierte en su forma activa, el ácido carboxílico del tazaroteno, mediante desesterificación. El ácido tazaroténico se une a los tres miembros de la familia de receptores del ácido retinoico (RAR): RARα, RARβ y RARɣ, pero muestra una selectividad relativa por RARβ y RARɣ y puede modificar la expresión génica.» Texto original en inglés: "Tazarotene is a retinoid prodrug which is converted to its active form, the carboxylic acid of tazarotene, by deesterification. Tazarotenic acid binds to all three members of the retinoic acid receptor (RAR) family: RARα, RARβ, and RARɣ, but shows relative selectivity for RARβ, and RARɣ and may modify gene expression." ([DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=021744d1-a6d7-4ad6-99c2-7187c24e64c6), versión del 2026-11-04; consultado el 2026-12-21). Según el conocimiento farmacológico general, el tazaroteno es un profármaco del ácido tazaroténico, un retinoide selectivo de los receptores RAR-beta y RAR-gamma que modula la diferenciación y proliferación de los queratinocitos y las señales inflamatorias de la piel.

Mecanísticamente, un retinoide podría influir de forma indirecta en alteraciones foliculares o sebáceas. Sin embargo, el vínculo con la dermatitis seborreica es débil: el tazaroteno no actúa sobre Malassezia, y sus efectos locales habituales (eritema, ardor, descamación, dermatitis irritativa) podrían empeorar una piel ya inflamada.

Por lo tanto, la predicción del modelo debe considerarse una hipótesis sin respaldo experimental ni clínico en los datos disponibles.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19977434 | TAZAT® GEL | GEL TOPICO | TAZAROTENO | Vigente |
| 19978012 | TAZAT®GEL 0.05 % | GEL TOPICO | TAZAROTENO | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-tazaroteno-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tazaroteno los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | GEL TOPICO | 2 |
| Titular del registro | PERCOS S.A | 2 |
| Descripción ATC | TAZAROTENO | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tazaroteno-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura que estudien directamente la dermatitis seborreica. Además, el perfil irritante del tazaroteno tópico podría ser desfavorable en esta condición.

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (por ejemplo, desde DrugBank)
- Prospecto de INVIMA con advertencias y contraindicaciones para completar la evaluación de seguridad
- Revisión sistemática de la literatura y estudios preclínicos o clínicos pequeños que evalúen el tazaroteno en dermatitis seborreica
- Evaluación de la tolerabilidad cutánea y de la compatibilidad de la vía y la formulación tópica

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=021744d1-a6d7-4ad6-99c2-7187c24e64c6) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

