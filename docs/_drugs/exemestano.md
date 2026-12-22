---
layout: default
title: Exemestano
parent: Solo Predicción del Modelo (L5)
nav_order: 354
evidence_level: L5
indication_count: 7
drugbank_id: DB00990
monitor_inn: "Exemestane"
predicted_indications: ["antithrombin deficiency type 2", "amenorrhea (disease)", "factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "thrombophilia", "migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-22
description: "Exemestano: nueva indicación predicha, Antithrombin deficiency type 2 (nivel de evidencia L5). Indicación original: EXEMESTANO"
---

# Exemestano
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

## Exemestano: Antithrombin deficiency type 2
{: .text-alpha }

## Resumen en Una Frase

Exemestano es un inhibidor esteroideo irreversible de la aromatasa que reduce los niveles de estrógenos.
El modelo TxGNN predice que podría ser útil para la **deficiencia de antitrombina tipo 2 (antithrombin deficiency type 2)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; es una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | EXEMESTANO |
| Nueva Indicación Predicha | Antithrombin deficiency type 2 |
| Puntaje de Predicción TxGNN | 0.9983 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Exemestano (traducción no oficial): «El crecimiento de las células del cáncer de mama puede ser dependiente de estrógenos. La aromatasa es la principal enzima que convierte los andrógenos en estrógenos tanto en mujeres premenopáusicas como posmenopáusicas. […] El exemestano es un inactivador esteroideo irreversible de la aromatasa, estructuralmente relacionado con el sustrato natural androstenediona.» Texto original en inglés: "Breast cancer cell growth may be estrogen-dependent. Aromatase is the principal enzyme that converts androgens to estrogens both in pre- and postmenopausal women. […] Exemestane is an irreversible, steroidal aromatase inactivator, structurally related to the natural substrate androstenedione." ([DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3), versión del 2025-12-24; consultado el 2026-12-21). Según la información conocida, exemestano es un inhibidor esteroideo irreversible de la aromatasa: bloquea la conversión de andrógenos en estrógenos y reduce el estradiol circulante.

La deficiencia de antitrombina tipo 2 es un defecto hereditario del gen SERPINC1 que altera la función de la antitrombina. No se identificó un vínculo mecanístico plausible: reducir los estrógenos no se espera que corrija un defecto genético de la antitrombina.

El puntaje alto (0,9983) parece reflejar una asociación basada en la estructura de la red del modelo, posiblemente a través de nodos relacionados con trombosis, sin respaldo biológico. Esta predicción debe considerarse especulativa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19903238 | AROMASIN25 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | EXEMESTANO | Vigente |
| 20044695 | HB ONCOFEME® 25 MG | TABLETA CUBIERTA (GRAGEA) | EXEMESTANO | Vigente |
| 20135023 | EXTANO® 25 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | EXEMESTANO | Vigente |
| 20141722 | EXEVITAE® 25 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | EXEMESTANO | Vigente |
| 20140252 | TUGEM 25 MG COMPRIMIDOS RECUBIERTOS | TABLETA RECUBIERTA | EXEMESTANO | Temp. no comerc - Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal dirigida (inhibidor de aromatasa); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Bajo |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo clínico ni publicación que estudie esta enfermedad, no se identificó un mecanismo plausible, y la predicción parece una asociación espuria derivada de la red del modelo. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis biológica explícita que vincule la inhibición de la aromatasa con la función de la antitrombina
- Revisión del prospecto aprobado para completar los datos de advertencias y contraindicaciones
- Evidencia preclínica o clínica que estudie directamente la deficiencia de antitrombina tipo 2 antes de cualquier consideración clínica

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

