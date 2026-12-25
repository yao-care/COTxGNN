---
layout: default
title: Tazarotene
parent: Solo Predicción del Modelo (L5)
nav_order: 607
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Tazarotene: nueva indicación predicha, Dermatitis seborreica (nivel de evidencia L5). Indicación original: Tazaroteno"
monitor_inn: "Tazarotene"
predicted_indications: ["seborrheic dermatitis", "seborrheic keratosis", "vulvar inverted follicular keratosis"]
---

# Tazarotene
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

## Tazaroteno: De Tazaroteno (indicación sin detallar en el registro) a Dermatitis Seborreica
{: .text-alpha }

## Resumen en Una Frase

Tazaroteno es un retinoide de uso tópico, registrado en Colombia como gel tópico, cuyo texto de indicación en el registro sanitario únicamente menciona el nombre del principio activo.
El modelo TxGNN predice que podría ser efectivo para **dermatitis seborreica**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección específica.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Tazaroteno (el registro no detalla la indicación) |
| Nueva Indicación Predicha | Dermatitis seborreica |
| Puntaje de Predicción TxGNN | 0.9979 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tazarotene (traducción no oficial): «El tazaroteno es un profármaco retinoide que se convierte en su forma activa, el ácido carboxílico del tazaroteno, mediante desesterificación. El ácido tazaroténico se une a los tres miembros de la familia de receptores del ácido retinoico (RAR): RARα, RARβ y RARγ, pero muestra una selectividad relativa por RARβ y RARγ, y puede modificar la expresión génica.» Texto original en inglés: "Tazarotene is a retinoid prodrug which is converted to its active form, the carboxylic acid of tazarotene, by deesterification. Tazarotenic acid binds to all three members of the retinoic acid receptor (RAR) family: RARα, RARβ, and RARγ, but shows relative selectivity for RARβ, and RARγ and may modify gene expression." ([DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e4e4b81-420e-4492-8a74-80b692a80057), versión del 2026-11-04; consultado el 2026-11-19). Según la información conocida, el tazaroteno es un retinoide tópico (profármaco convertido en ácido tazaroténico) que se une a los receptores del ácido retinoico (RAR-α, RAR-β y RAR-γ), con mayor afinidad por RAR-β. Su uso clínico documentado incluye acné, psoriasis en placas, reducción de arrugas y pigmentación, y en la UE tiene designación huérfana para ictiosis congénitas.

Mecanísticamente, el tazaroteno normaliza la diferenciación de los queratinocitos y reduce la hiperproliferación epidérmica y la inflamación. Estos efectos son plausiblemente relevantes para la descamación y la inflamación de la dermatitis seborreica, otra enfermedad cutánea con alteración de la epidermis.

Es importante señalar que este vínculo es solo predictivo: no hay ensayos ni literatura en los datos compilados que lo respalden. Además, la irritación cutánea propia de los retinoides podría empeorar una condición que ya implica alteración de la barrera cutánea.

### Otras predicciones del modelo

| Indicación predicha | Puntaje TxGNN | Nivel de evidencia | Recomendación |
|------|------|------|------|
| Queratosis seborreica | 0.9951 | L5 | Pregunta de investigación |
| Queratosis folicular invertida vulvar | 0.9938 | L5 | Hold |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para dermatitis seborreica.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para dermatitis seborreica.

Como referencia, para la segunda predicción (queratosis seborreica) existen dos publicaciones que ofrecen solo contexto indirecto:

<!-- review:begin co-lic-20261105-tazarotene-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros pertenecen a PERCOS S.A. y se encuentran cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tazarotene-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36215682](https://pubmed.ncbi.nlm.nih.gov/36215682/) | 2023 | Revisión sistemática | J Dermatol Treat | Evalúa eficacia y seguridad de tratamientos tópicos para queratosis seborreicas (26 reportes incluidos). No se puede confirmar a partir de los datos que el tazaroteno haya sido evaluado |
| [15090020](https://pubmed.ncbi.nlm.nih.gov/15090020/) | 2004 | Estudio clínico comparativo | Int J Dermatol | Compara crioterapia estándar con calcipotrieno, tazaroteno e imiquimod tópicos en queratosis seborreicas |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19977434 | TAZAT® GEL | GEL TOPICO | TAZAROTENO | Vigente |
| 19978012 | TAZAT®GEL 0.05 % | GEL TOPICO | TAZAROTENO | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-tazarotene-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tazarotene los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | GEL TOPICO | 2 |
| Titular del registro | PERCOS S.A | 2 |
| Descripción ATC | TAZAROTENO | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tazarotene-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no según prospecto)**: respuesta fotoparoxística, enfermedad por fotosensibilidad y quemadura solar.
- **Interacciones farmacológicas**: no se identificaron interacciones con otros fármacos. Los datos corresponden a la farmacología de unión a los receptores del ácido retinoico (RAR-α, RAR-β, RAR-γ).
- **Consideraciones adicionales de las predicciones**: el tazaroteno es un retinoide teratogénico, por lo que el embarazo requiere evaluación cuidadosa. La irritación cutánea o de mucosas (por ejemplo, en zona vulvar) también debe considerarse.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para dermatitis seborreica tiene un puntaje alto del modelo, pero carece de ensayos clínicos y literatura que la respalden (nivel L5). Además, faltan datos de seguridad del prospecto.

<!-- review:begin co-lic-20261105-tazarotene-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el producto no tiene registros vigentes en Colombia y faltan datos de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tazarotene-2 -->

**Para avanzar se necesita:**
- Obtener las advertencias y contraindicaciones del prospecto desde INVIMA (brecha bloqueante para el tamizaje de seguridad)
- Completar los datos del mecanismo de acción desde DrugBank
- Revisión de literatura específica sobre tazaroteno en dermatitis seborreica y, de ser posible, estudios exploratorios
- Evaluar la compatibilidad de vía de administración y la tolerabilidad cutánea (irritación y fotosensibilidad)
- Confirmar la situación regulatoria, dado que el medicamento está comercializado y cuenta con 2 licencias válidas de 2
- Priorizar, como pregunta de investigación, la predicción de queratosis seborreicas (nivel L4), revisando si los estudios existentes realmente evaluaron tazaroteno

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros pertenecen a PERCOS S.A. y se encuentran cancelados; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el producto no tiene registros vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e4e4b81-420e-4492-8a74-80b692a80057) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

