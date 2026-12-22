---
layout: default
title: Flutamida
parent: Solo Predicción del Modelo (L5)
nav_order: 388
evidence_level: L5
indication_count: 8
drugbank_id: DB00499
monitor_inn: "Flutamide"
predicted_indications: ["fibroma of prostate", "Brenner tumor", "benign reproductive system neoplasm", "prostate leiomyoma", "benign prostate phyllodes tumor", "HIV infectious disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome"]
last_modified_at: 2026-12-22
description: "Flutamida: nueva indicación predicha, fibroma de próstata (fibroma of prostate) (nivel de evidencia L5). Indicación original: FLUTAMIDA"
---

# Flutamida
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

## Flutamida: fibroma de próstata (fibroma of prostate)
{: .text-alpha }

## Resumen en Una Frase

Flutamida es un antiandrógeno no esteroideo que bloquea el receptor de andrógenos.
El modelo TxGNN predice que podría ser efectivo para **fibroma de próstata (fibroma of prostate)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que estudien directamente esta enfermedad, por lo que la predicción se basa únicamente en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | FLUTAMIDA |
| Nueva Indicación Predicha | fibroma de próstata (fibroma of prostate) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Flutamida es (traducción no oficial): «Antagonista del receptor de andrógenos». Texto original en inglés: "Androgen Receptor antagonist" ([ChEMBL CHEMBL806 (flutamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL806), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, flutamida es un antagonista no esteroideo del receptor de andrógenos, por lo que un efecto sobre el tejido estromal de la próstata dependiente de andrógenos es biológicamente plausible.

El puntaje de predicción es muy alto (0,9998), pero no se aportaron ensayos clínicos ni literatura sobre esta lesión benigna rara. La señal probablemente refleja la cercanía del modelo con otras enfermedades de la próstata y no evidencia directa. Por ello, la plausibilidad mecanística debe tomarse como una hipótesis y no como una demostración.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para fibroma de próstata.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 35440 | ETACONIL DE 250 MG COMPRIMIDOS | TABLETA | FLUTAMIDA | Vigente |
| 20121572 | FLUTAMIDA 250 MG TABLETAS | TABLETA | FLUTAMIDA | Temp. no comerc - Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal dirigida (antiandrógeno), no citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Función hepática (por el riesgo conocido de hepatotoxicidad); consultar el prospecto para otros parámetros |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. Como referencia, la literatura compilada para otra predicción menciona una preocupación conocida de hepatotoxicidad con flutamida, lo que pesa en contra de su uso en enfermedades benignas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto, pero no existe ningún ensayo ni publicación que estudie el fibroma de próstata, por lo que el nivel de evidencia es L5. Además, se trata de una lesión benigna rara en la que el riesgo de hepatotoxicidad de flutamida es difícil de justificar.

**Para avanzar se necesita:**
- Evidencia clínica o preclínica que estudie directamente el fibroma de próstata
- Datos del mecanismo de acción confirmados desde fuentes farmacológicas
- Advertencias y contraindicaciones del prospecto de INVIMA
- Evaluación de la relación beneficio-riesgo hepático para una enfermedad benigna

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL806 (flutamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL806) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL806 (flutamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL806) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

