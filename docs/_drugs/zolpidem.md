---
layout: default
title: Zolpidem
parent: Solo Predicción del Modelo (L5)
nav_order: 670
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Zolpidem: nueva indicación predicha, Tortícolis paroxística benigna de la infancia (nivel de evidencia L5). Indicación original: ZOLPIDEM"
monitor_inn: "zolpidem"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
---

# Zolpidem
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Zolpidem: De Indicación Registrada (sin descripción específica) a Tortícolis paroxística benigna de la infancia
{: .text-alpha }

## Resumen en Una Frase

Zolpidem es un hipnótico no benzodiacepínico (fármaco "Z") registrado en Colombia con múltiples licencias sanitarias; el texto de indicación registrado solo dice "ZOLPIDEM".
El modelo TxGNN predice que podría ser efectivo para **trastorno del sueño con dificultad para iniciar y mantener el sueño**, con **0 ensayos clínicos registrados** y **19 publicaciones** que respaldan esta dirección.
Cabe aclarar que esta predicción coincide en la práctica con el uso clínico ya establecido del fármaco (insomnio), por lo que no constituye un reposicionamiento genuino.

<!-- review:begin co-lic-20261105-zolpidem-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Zolpidem es un hipnótico no benzodiacepínico (fármaco "Z") registrado en Colombia con múltiples licencias sanitarias, todas actualmente canceladas; el texto de indicación registrado solo dice "ZOLPIDEM"." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-zolpidem-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ZOLPIDEM (el registro no detalla una indicación específica) |
| Nueva Indicación Predicha | Trastorno del sueño, inicio y mantenimiento del sueño |
| Puntaje de Predicción TxGNN | 0.9926 |
| Nivel de Evidencia | L5 (según la evaluación incluida en los datos, basada en guías, metaanálisis y un ECA de Fase 3 de la literatura; no hay ensayos registrados) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 6) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Zolpidem (traducción no oficial): «El zolpidem es un modulador positivo del receptor GABA A que, según se presume, ejerce sus efectos terapéuticos en el tratamiento a corto plazo del insomnio mediante su unión al sitio de las benzodiazepinas de los receptores GABA A que contienen la subunidad α1, lo que aumenta la frecuencia de apertura del canal de cloruro y da lugar a la inhibición de la excitación neuronal.» Texto original en inglés: "Zolpidem is a GABA A receptor positive modulator presumed to exert its therapeutic effects in the short-term treatment of insomnia through binding to the benzodiazepine site of α1 subunit containing GABA A receptors, increasing the frequency of chloride channel opening resulting in the inhibition of neuronal excitation." ([DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97), versión del 2025-02-07; consultado el 2026-11-19). Según la información conocida, zolpidem actúa como modulador alostérico positivo del receptor GABA-A, con afinidad preferente por la subunidad alfa-1. Esto favorece la sedación y acorta la latencia del sueño.

Esta acción coincide directamente con la fisiopatología de la dificultad para iniciar y mantener el sueño. La literatura revisada describe a zolpidem como hipnótico de uso muy extendido, incluido en guías clínicas para el tratamiento farmacológico del insomnio crónico.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se muestran las publicaciones más relevantes, priorizando ECA, metaanálisis y guías sobre revisiones narrativas.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31880796](https://pubmed.ncbi.nlm.nih.gov/31880796/) | 2019 | ECA (Fase 3) | JAMA Netw Open | Compara lemborexant con placebo y zolpidem de liberación prolongada en adultos mayores con insomnio |
| [31859791](https://pubmed.ncbi.nlm.nih.gov/31859791/) | 2020 | Ensayo aleatorizado | Rev Bras Psiquiatr | Evalúa seguridad y eficacia de zolpidem sublingual 5 mg frente a oral 10 mg durante 3 meses |
| [35843245](https://pubmed.ncbi.nlm.nih.gov/35843245/) | 2022 | Metaanálisis en red | Lancet | Compara la eficacia de intervenciones farmacológicas para el insomnio agudo y a largo plazo en adultos |
| [34121443](https://pubmed.ncbi.nlm.nih.gov/34121443/) | 2021 | Metaanálisis en red | J Manag Care Spec Pharm | Compara lemborexant con otros tratamientos del insomnio en eficacia y seguridad |
| [27998379](https://pubmed.ncbi.nlm.nih.gov/27998379/) | 2017 | Guía clínica | J Clin Sleep Med | Recomendaciones de la AASM para el tratamiento farmacológico del insomnio crónico en adultos |
| [39923608](https://pubmed.ncbi.nlm.nih.gov/39923608/) | 2025 | Guía/consenso | Sleep Med | Consenso europeo sobre cambio o retirada de hipnóticos en insomnio crónico |
| [41187937](https://pubmed.ncbi.nlm.nih.gov/41187937/) | 2025 | Guía clínica | Arq Neuropsiquiatr | Guía brasileña sobre abuso y dependencia de fármacos Z |
| [29487083](https://pubmed.ncbi.nlm.nih.gov/29487083/) | 2018 | Revisión | Pharmacol Rev | Revisa fármacos para el insomnio más allá de las benzodiacepinas y los efectos adversos de los fármacos Z |
| [30058034](https://pubmed.ncbi.nlm.nih.gov/30058034/) | 2018 | Revisión | Drugs Aging | Recomendaciones de manejo farmacológico del insomnio en ancianos |
| [22424586](https://pubmed.ncbi.nlm.nih.gov/22424586/) | 2012 | Revisión | Expert Opin Pharmacother | Revisión de zolpidem, el hipnótico más prescrito en EE. UU. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19927197 | ZOLPIDEM 10 MG TABLETAS | TABLETA RECUBIERTA | ZOLPIDEM | Vigente |
| 19963349 | ZOLPIDEM TABLETAS RECUBIERTASPOR 10 MG. | TABLETA RECUBIERTA | ZOLPIDEM | Vigente |
| 20233478 | ZOLNOX® SL 5MG | TABLETA SUBLINGUAL | ZOLPIDEM | Vigente |
| 20233480 | ZOLNOX® 10MG | TABLETA | ZOLPIDEM | Vigente |
| 20233494 | ZOLPIDEM HEMITARTRATO 5MG | TABLETA SUBLINGUAL | ZOLPIDEM | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-zolpidem-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Zolpidem los datos contienen 7 registro(s): 6 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 2 |
| Forma farmacéutica | TABLETA SUBLINGUAL | 2 |
| Forma farmacéutica | TABLETA | 2 |
| Titular del registro | EUROFARMA COLOMBIA S.A.S. | 2 |
| Titular del registro | MOMENTA FARMACEUTICA S.A.S. | 2 |
| Titular del registro | TECNOQUIMICAS S.A. (PLANTA JAMUNDI) | 1 |
| Titular del registro | GENFAR S.A. | 1 |
| Descripción ATC | ZOLPIDEM | 6 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 6 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-zolpidem-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** trastorno de ansiedad, trastorno neurótico, trastorno distímico, enfermedad hepática, enfermedad de la vesícula biliar, apnea obstructiva del sueño y síndromes de apnea del sueño, síndrome de hipoventilación central congénita, síndrome de Haddad, trastorno amnésico, amnesia retrógrada, trastornos por uso de sustancias, abuso/dependencia de sustancias y trastorno por déficit de atención e hiperactividad (incluido el tipo inatento).
- **Precauciones señaladas en el análisis de la evidencia:** conductas complejas del sueño (advertencia en recuadro), deterioro al día siguiente, especial cautela en adultos mayores (criterios de Beers) y riesgo de dependencia.
- **Interacciones farmacológicas:** se identificaron 274 interacciones en total. Entre las principales:
  - **Mayor:** morfina y morfina liposomal (riesgo de depresión del sistema nervioso central).
  - **Moderada:** bupropión, aprepitant, dexametasona, cimetidina, claritromicina, dronabinol, nabilona, metoclopramida, miconazol, clotrimazol, fenilbutirato de glicerol, opio, sibutramina y troglitazona.
  - **Nivel desconocido:** calcitriol, vitamina A, fentermina y pantoprazol.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
La literatura aporta guías, metaanálisis y un ECA de Fase 3 que respaldan el uso de zolpidem en el insomnio, pero no hay ensayos clínicos registrados y esta indicación es en la práctica el uso ya establecido, no un reposicionamiento. Además, el medicamento está comercializado en Colombia y cuenta con 6 registros sanitarios vigentes.

**Para avanzar se necesita:**
- Verificar la situación regulatoria y la disponibilidad actual del fármaco en Colombia (está comercializado y hay 6 registros sanitarios vigentes).
- Obtener el prospecto de INVIMA para confirmar advertencias y contraindicaciones oficiales.
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir medidas de seguridad: restricción de duración del tratamiento, precaución en adultos mayores, evaluación de riesgo de dependencia y revisión de combinaciones con depresores del sistema nervioso central.

**Otras predicciones del modelo (con decisión Hold):**
- *Torticolis paroxística benigna de la infancia* (TxGNN 0.9926, L5): sin ensayos ni literatura, sin vínculo mecanístico claro y uso en lactantes inapropiado por seguridad.
- *Agorafobia* (TxGNN 0.9925, L5): sin ensayos ni literatura; zolpidem tiene actividad ansiolítica mínima y las guías favorecen ISRS/IRSN y terapia cognitivo-conductual.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "todas actualmente canceladas" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 6 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

