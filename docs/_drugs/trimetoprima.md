---
layout: default
title: Trimetoprima
parent: Solo Predicción del Modelo (L5)
nav_order: 846
evidence_level: L5
indication_count: 1
drugbank_id: DB00440
monitor_inn: "Trimethoprim"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-12-22
description: "Trimetoprima: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). Indicación original: SULFAMETOXAZOL Y TRIMETOPRIM"
---

# Trimetoprima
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

## Trimetoprima: Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Trimetoprima es un antibacteriano que en Colombia se comercializa principalmente en asociación con sulfametoxazol.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | SULFAMETOXAZOL Y TRIMETOPRIM; ANTIBIOTICOS DIFERENTES COMBINACIONES |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9957 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 20) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Trimetoprima (traducción no oficial): «La trimetoprima bloquea la producción de ácido tetrahidrofólico a partir de ácido dihidrofólico al unirse a la enzima necesaria, la dihidrofolato reductasa, e inhibirla de forma reversible. Esta unión es mucho más fuerte para la enzima bacteriana que para la enzima correspondiente de los mamíferos.» Texto original en inglés: "Trimethoprim blocks the production of tetrahydrofolic acid from dihydrofolic acid by binding to and reversibly inhibiting the required enzyme, dihydrofolate reductase. This binding is very much stronger for the bacterial enzyme than for the corresponding mammalian enzyme." ([DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597), versión del 2026-11-15; consultado el 2026-12-21). Según la información conocida, trimetoprima es un antibacteriano que inhibe la enzima dihidrofolato reductasa bacteriana y bloquea la síntesis de folato. Su uso es habitual junto con sulfametoxazol. Mecanísticamente, esto podría ser aplicable a cuadros oculares de origen infeccioso, pero este razonamiento es una hipótesis y no está respaldado por estudios en los datos compilados.

La queratoconjuntivitis epitelial punteada es una afección inflamatoria de la superficie ocular, con causas infecciosas y no infecciosas. No se cuenta con un análisis de similitud entre esta enfermedad y las condiciones para las que el fármaco está registrado, ni con una evaluación de compatibilidad de vías de administración (los datos aparecen como pendientes). Una de las licencias locales corresponde a un ungüento oftálmico de antibióticos en combinación, pero esto no equivale a evidencia de eficacia para esta enfermedad.

El puntaje del modelo (0,9957) es un resultado computacional y no constituye evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

Los datos compilados muestran al menos 20 registros sanitarios vigentes (la lista puede ser parcial), todos con estado válido. Los productos son mayoritariamente combinaciones de sulfametoxazol y trimetoprima, por lo que no describen la aprobación del principio activo único. Se presentan en tabletas, suspensión oral, solución inyectable y ungüento oftálmico.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19904212 | TRIMETOPRIM SULFA TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19939728 | SUPRIBAC®F SUSPENSIÓN | SUSPENSION ORAL | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19940672 | SUPRIBAC SIMPLE SUSPENSION | SUSPENSION ORAL | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19951050 | TRIMETROPRIMA160 MGSULFAMETOXAZOL 800 MG TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19951051 | DECASULF FORTE TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (0,9957), sin ensayos clínicos ni literatura sobre esta enfermedad (nivel L5), y sin datos de seguridad ni de mecanismo de acción.

**Para avanzar se necesita:**
- Obtener y revisar las advertencias y contraindicaciones del prospecto de INVIMA.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una búsqueda sistemática de literatura y ensayos sobre queratoconjuntivitis epitelial punteada y trimetoprima.
- Evaluar la compatibilidad de la vía de administración (oftálmica) y la disponibilidad de formulaciones apropiadas.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

