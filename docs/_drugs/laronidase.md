---
layout: default
title: Laronidase
parent: Solo Predicción del Modelo (L5)
nav_order: 381
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "laronidase"
predicted_indications: ["Sanfilippo syndrome"]
description: "Laronidase: nueva indicación predicha, Síndrome de Sanfilippo (Sanfilippo syndrome) (nivel de evidencia L5). Indicación original: LARONIDASA"
---

# Laronidase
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

## Laronidase: Síndrome de Sanfilippo (Sanfilippo syndrome)
{: .text-alpha }

## Resumen en Una Frase

Laronidasa es una terapia de reemplazo enzimático basada en alfa-L-iduronidasa recombinante que figura en los datos del INVIMA en Colombia (ALDURAZYME®).
El modelo TxGNN predice que podría ser efectiva para el **síndrome de Sanfilippo (Sanfilippo syndrome)**, pero la evidencia es débil: **0 ensayos clínicos** y **8 publicaciones**, ninguna de las cuales estudia directamente esta enfermedad.

<!-- review:begin co-lic-20261201s-laronidase-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Laronidasa es una terapia de reemplazo enzimático basada en alfa-L-iduronidasa recombinante, comercializada actualmente en Colombia." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-laronidase-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LARONIDASA |
| Nueva Indicación Predicha | Síndrome de Sanfilippo (Sanfilippo syndrome) |
| Puntaje de Predicción TxGNN | 0.9922 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Laronidase (traducción no oficial): «Los trastornos por depósito de mucopolisacáridos se deben a la deficiencia de enzimas lisosómicas específicas necesarias para el catabolismo de los glucosaminoglucanos (GAG). La mucopolisacaridosis I (MPS I) se caracteriza por la deficiencia de α-L-iduronidasa, una hidrolasa lisosómica que cataliza la hidrólisis de los residuos terminales de ácido α-L-idurónico del dermatán sulfato y del heparán sulfato. […] La captación de ALDURAZYME por las células hacia los lisosomas está mediada, muy probablemente, por la unión de las cadenas de oligosacáridos con manosa-6-fosfato terminal de la laronidasa a receptores específicos de manosa-6-fosfato.» Texto original en inglés: "Mucopolysaccharide storage disorders are caused by the deficiency of specific lysosomal enzymes required for the catabolism of glycosaminoglycans (GAG). Mucopolysaccharidosis I (MPS I) is characterized by the deficiency of α-L-iduronidase, a lysosomal hydrolase which catalyzes the hydrolysis of terminal α-L-iduronic acid residues of dermatan sulfate and heparan sulfate. […] ALDURAZYME uptake by cells into lysosomes is most likely mediated by the mannose-6-phosphate-terminated oligosaccharide chains of laronidase binding to specific mannose-6-phosphate receptors." ([DailyMed: Aldurazyme (laronidase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a80ac249-cae4-41f3-88bb-344088b20e60), versión del 2026-09-11; consultado el 2026-11-19). Según la literatura consultada, laronidasa es una enzima alfa-L-iduronidasa recombinante que se administra por vía intravenosa para reemplazar la enzima deficiente en la enfermedad para la que se desarrolló.

El síndrome de Sanfilippo (mucopolisacaridosis tipo III) y esa enfermedad comparten la acumulación de heparán sulfato. Esto probablemente explica el puntaje alto del modelo.

Sin embargo, esta relación es débil desde el punto de vista mecanístico:
- El síndrome de Sanfilippo se debe a la deficiencia de otras enzimas de la degradación del heparán sulfato (SGSH, NAGLU, HGSNAT o GNS), no de alfa-L-iduronidasa. Por eso laronidasa no repone la enzima que falta, y compartir el sustrato no implica que pueda eliminar los intermediarios bloqueados propios de esta enfermedad.
- El síndrome de Sanfilippo se caracteriza sobre todo por compromiso del sistema nervioso central, y las enzimas administradas por vía intravenosa no atraviesan la barrera hematoencefálica de forma apreciable.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Todas las publicaciones disponibles se refieren a otra mucopolisacaridosis (tipo I) o a modelos celulares. Ninguna aporta evidencia directa en síndrome de Sanfilippo.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15126990](https://pubmed.ncbi.nlm.nih.gov/15126990/) | 2004 | ECA | The Journal of Pediatrics | Estudio multinacional, doble ciego y controlado con placebo que confirmó la eficacia y seguridad de laronidasa en mucopolisacaridosis tipo I. Evidencia indirecta para Sanfilippo. |
| [40830667](https://pubmed.ncbi.nlm.nih.gov/40830667/) | 2025 | ECA (fase III, cruzado) | Scientific Reports | Compara una laronidasa biosimilar con la de referencia para mantener los glicosaminoglicanos urinarios en mucopolisacaridosis tipo I. Evidencia indirecta. |
| [32340185](https://pubmed.ncbi.nlm.nih.gov/32340185/) | 2020 | Revisión | International Journal of Molecular Sciences | Resume la efectividad y las limitaciones de la terapia de reemplazo enzimático intravenosa en varias mucopolisacaridosis. Los datos posteriores a la comercialización son a veces contradictorios. |
| [31020996](https://pubmed.ncbi.nlm.nih.gov/31020996/) | 2019 | Revisión sistemática | Journal of Inherited Metabolic Disease | Los datos para evaluar la efectividad en el mundo real de la terapia enzimática en mucopolisacaridosis tipo I son limitados. |
| [12196045](https://pubmed.ncbi.nlm.nih.gov/12196045/) | 2002 | Revisión | BioDrugs | Descripción del desarrollo de laronidasa como terapia enzimática de reemplazo. |
| [15794739](https://pubmed.ncbi.nlm.nih.gov/15794739/) | 2005 | Cohorte / experiencia clínica | Expert Opinion on Pharmacotherapy | Primeros cinco años de experiencia clínica con laronidasa en mucopolisacaridosis tipo I. |
| [33139350](https://pubmed.ncbi.nlm.nih.gov/33139350/) | 2021 | Cohorte observacional | Archives of Disease in Childhood | Mejoró el tiempo hasta el tratamiento, pero no el tiempo hasta el diagnóstico en mucopolisacaridosis tipo I. |
| [23251908](https://pubmed.ncbi.nlm.nih.gov/23251908/) | 2012 | In vitro / preclínico | Acta Biochimica Polonica | Compara en cultivos celulares el silenciamiento génico con siRNA frente a la terapia enzimática. Laronidasa no mostró citotoxicidad. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19961931 | ALDURAZYME ® | SOLUCION INYECTABLE | LARONIDASA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-laronidase-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Laronidase los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | SANOFI AVENTIS DE COLOMBIA S.A | 1 |
| Descripción ATC | LARONIDASA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-laronidase-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 2 interacciones de nivel menor (fuente: DDInter):
  - Cloroquina
  - Procaína

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
- El puntaje del modelo es alto (0,9922), pero no hay ensayos clínicos ni publicaciones que estudien directamente el síndrome de Sanfilippo, por lo que el nivel de evidencia es L5.
- Laronidasa no repone las enzimas deficientes en esta enfermedad y no cruza de forma apreciable la barrera hematoencefálica, por lo que la plausibilidad mecanística es baja.

**Para avanzar se necesita:**
- Estudios preclínicos que muestren si alfa-L-iduronidasa puede degradar los sustratos acumulados en el síndrome de Sanfilippo.
- Evaluación de estrategias para llegar al sistema nervioso central (por ejemplo, vías de administración distintas de la intravenosa).
- Datos del mecanismo de acción.
- Advertencias y contraindicaciones del prospecto aprobado en Colombia, aún no disponibles.

<!-- review:begin co-lic-20261031-laronidase-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Datos del mecanismo de acción / Situación regulatoria vigente en Colombia (registro cancelado)" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-laronidase-1 -->

---

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Situación regulatoria vigente en Colombia (registro cancelado)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Aldurazyme (laronidase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a80ac249-cae4-41f3-88bb-344088b20e60) |
| 2026-12-01 | „comercializada actualmente en Colombia“ → figura en los datos del INVIMA (ALDURAZYME®) | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Aldurazyme (laronidase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a80ac249-cae4-41f3-88bb-344088b20e60) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Aldurazyme (laronidase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a80ac249-cae4-41f3-88bb-344088b20e60) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

