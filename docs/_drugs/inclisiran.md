---
layout: default
title: Inclisiran
parent: Solo Predicción del Modelo (L5)
nav_order: 340
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Inclisiran: nueva indicación predicha, Deficiencia de potasio (potassium deficiency disease) (nivel de evidencia L5). Indicación original: INCLISIRÁN"
monitor_inn: "inclisiran"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
---

# Inclisiran
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Inclisirán: De Hipercolesterolemia (LDL-C elevado) a Deficiencia de Potasio
{: .text-alpha }

## Resumen en Una Frase

Inclisirán es un ARN interferente pequeño (siRNA) que actúa sobre el ARNm de PCSK9 en el hígado y se utiliza para reducir el colesterol LDL (LDL-C). El modelo TxGNN predice que podría ser efectivo para la **deficiencia de potasio**, pero esta predicción no cuenta con **ningún ensayo clínico ni publicación** que la respalde.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | INCLISIRÁN (el registro sanitario no detalla la indicación; el uso conocido del fármaco es la reducción del LDL-C) |
| Nueva Indicación Predicha | Deficiencia de potasio (potassium deficiency disease) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Inclisiran (traducción no oficial): «El inclisirán es un ácido ribonucleico interferente pequeño (ARNip) bicatenario, conjugado en la cadena sentido con N-acetilgalactosamina (GalNAc) triantenaria para facilitar su captación por los hepatocitos. En los hepatocitos, el inclisirán utiliza el mecanismo de interferencia por ARN y dirige la degradación catalítica del ARNm de PCSK9.» Texto original en inglés: "Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9." ([DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44), versión del 2026-08-19; consultado el 2026-11-19). Según la información conocida, inclisirán es un siRNA que silencia el ARNm de PCSK9 en los hepatocitos, lo que aumenta los receptores de LDL y reduce el LDL-C.

No se identifica un vínculo mecanístico plausible con la deficiencia de potasio: inclisirán no tiene un papel conocido en la homeostasis del potasio. El puntaje alto del modelo es solo una predicción computacional, sin ensayos ni literatura que la sustenten, por lo que debe interpretarse con mucha cautela.

Otras indicaciones predichas (esofagopatías, migraña, malformaciones aórticas, enfermedad de Raynaud) tampoco muestran una conexión mecanística establecida. La única con ensayos asociados es la malformación aórtica, pero esos ensayos parecen corresponder a hipercolesterolemia familiar pediátrica y no a esa enfermedad (probable error de mapeo de datos).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para deficiencia de potasio.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20201339 | SYBRAVA® 284 MG SOLUCION PARA INYECCION | SOLUCION INYECTABLE | INCLISIRÁN | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas en la consulta realizada, y no se dispone de advertencias ni contraindicaciones del prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos, literatura ni mecanismo plausible que la respalde.

<!-- review:begin co-lic-20261105-inclisiran-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa únicamente en el modelo (L5), sin ensayos, literatura ni mecanismo plausible que la respalde. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-inclisiran-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), indispensable antes de cualquier evaluación de seguridad
- Completar los datos de mecanismo de acción desde DrugBank
- Justificar biológicamente un posible vínculo entre el silenciamiento de PCSK9 y el metabolismo del potasio, o priorizar otra indicación predicha
- Verificar en ClinicalTrials.gov las condiciones de los ensayos NCT06597019 y NCT06597006, que parecen corresponder a hipercolesterolemia familiar pediátrica y no a la indicación predicha

<!-- review:begin co-lic-20261031-inclisiran-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Verificar en ClinicalTrials.gov las condiciones de los ensayos NCT06597019 y NCT06597006, que parecen corresponder a hipercolesterolemia familiar pediátrica y no a la indicación predicha / Aclarar la situación regulatoria (registro cancelado) si se considera una vía local de desarrollo" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-inclisiran-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria (registro cancelado) si se considera una vía local de desarrollo" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

