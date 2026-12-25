---
layout: default
title: Sulfadiazine
parent: Solo Predicción del Modelo (L5)
nav_order: 595
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Sulfadiazine: nueva indicación predicha, Neumocistosis (nivel de evidencia L5). Indicación original: SULFADIAZINA"
monitor_inn: "Sulfadiazine"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis"]
---

# Sulfadiazine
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

## Sulfadiazina: De SULFADIAZINA (indicación registrada sin detalle) a Neumocistosis
{: .text-alpha }

## Resumen en Una Frase

Sulfadiazina es una sulfonamida antibacteriana cuyo único registro sanitario en Colombia (LIMISULF® 500 MG TABLETAS) figura con la indicación genérica "SULFADIAZINA".
El modelo TxGNN predice que podría ser efectivo para **neumocistosis**, pero no hay ensayos clínicos registrados y solo se recopilaron **20 publicaciones** de apoyo indirecto (en su mayoría revisiones y reportes sobre infecciones oportunistas y toxoplasmosis).
La evidencia directa para esta nueva indicación es muy limitada.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | SULFADIAZINA (el registro no detalla una indicación clínica específica) |
| Nueva Indicación Predicha | Neumocistosis |
| Puntaje de Predicción TxGNN | 0.9939 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Sulfadiazine (traducción no oficial): «Las sulfonamidas sistémicas son agentes bacteriostáticos que tienen un espectro de actividad similar. Las sulfonamidas inhiben de forma competitiva la síntesis bacteriana de ácido fólico (ácido pteroilglutámico) a partir del ácido aminobenzoico. Las cepas resistentes son capaces de utilizar precursores del ácido fólico o ácido fólico preformado.» Texto original en inglés: "The systemic sulfonamides are bacteriostatic agents having a similar spectrum of activity. Sulfonamides competitively inhibit bacterial synthesis of folic acid (pteroylglutamic acid) from aminobenzoic acid. Resistant strains are capable of utilizing folic acid precursors or preformed folic acid." ([DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91), versión del 2024-09-24; consultado el 2026-11-19). Según la información conocida, la sulfadiazina es una sulfonamida que inhibe la enzima dihidropteroato sintasa en la vía de síntesis del folato. Esta vía es esencial para muchos microorganismos, por lo que su eficacia antiinfecciosa está establecida de forma general.

*Pneumocystis jirovecii* se trata con una sulfonamida relacionada, el sulfametoxazol (combinado con trimetoprima), por lo que existe una justificación mecanística a nivel de clase. Además, la literatura recopilada describe que la combinación pirimetamina-sulfadiazina se ha usado en pacientes con SIDA para tratar neumonía por *Pneumocystis* y toxoplasmosis, y que mutaciones en el gen DHPS de *P. jirovecii* generan resistencia cruzada a las sulfas, lo que confirma que esta enzima es la diana relevante.

Sin embargo, la literatura se centra sobre todo en infecciones por *Toxoplasma*, infecciones oportunistas en SIDA y toxicidad de sulfonamidas, y no evalúa directamente la sulfadiazina sola para neumocistosis. El alto puntaje del modelo probablemente refleja la similitud de clase con las sulfonamidas. Además, la trimetoprima-sulfametoxazol es el tratamiento estándar de primera línea, lo que reduce la necesidad de reposicionar la sulfadiazina.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se muestran las publicaciones más relevantes (todas son revisiones o estudios no controlados; no se identificaron ECA).

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2645082](https://pubmed.ncbi.nlm.nih.gov/2645082/) | 1989 | Sin clasificar | Clinical Pharmacy | Uso de pirimetamina-sulfadiazina para neumonía por *Pneumocystis carinii* y toxoplasmosis en SIDA |
| [15673759](https://pubmed.ncbi.nlm.nih.gov/15673759/) | 2005 | Sin clasificar | Antimicrob Agents Chemother | Mutaciones en el gen DHPS de *P. jirovecii* confieren resistencia cruzada a las sulfas |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Revisión | American Family Physician | Fármacos antiparasitarios; quinina-pirimetamina-sulfadiazina para malaria resistente y trimetoprima-sulfametoxazol para neumonía por *Pneumocystis* |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revisión | Drugs | Terapia y profilaxis de infecciones protozoarias sistémicas, incluyendo *P. carinii* y *Toxoplasma* |
| [2011633](https://pubmed.ncbi.nlm.nih.gov/2011633/) | 1991 | Revisión | Primary Care | Enfermedades parasitarias asociadas al SIDA; la neumonía por *P. carinii* es la infección oportunista más común |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Revisión | Clinical Pharmacy | Tratamiento de complicaciones infecciosas del SIDA |
| [7909657](https://pubmed.ncbi.nlm.nih.gov/7909657/) | 1994 | Revisión | Annals of Internal Medicine | Avances en el manejo de infecciones oportunistas relacionadas con el SIDA |
| [9122147](https://pubmed.ncbi.nlm.nih.gov/9122147/) | 1997 | Sin clasificar | Presse Medicale | Prevención de infecciones parasitarias en pacientes VIH; trimetoprima-sulfametoxazol es de elección para *Pneumocystis* |
| [2060528](https://pubmed.ncbi.nlm.nih.gov/2060528/) | 1991 | Sin clasificar | Eur J Clin Microbiol Infect Dis | Seguimiento de 35 pacientes con SIDA en terapia de mantenimiento para toxoplasmosis, con recaídas de toxoplasmosis y neumocistosis |
| [9562233](https://pubmed.ncbi.nlm.nih.gov/9562233/) | 1998 | Revisión | Int J Clin Pharmacol Ther | Nefrotoxicidad de antiinfecciosos, incluida la obstrucción tubular por precipitación de sulfonamidas |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20077550 | LIMISULF® 500 MG TABLETAS | TABLETA | SULFADIAZINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-sulfadiazine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Sulfadiazine los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | LIMINAL THERAPEUTICS S.A.S. | 1 |
| Descripción ATC | SULFADIAZINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-sulfadiazine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo (según el grafo de conocimiento TxGNN, no según prospecto)**: porfiria (hereditaria y de metabolismo de porfirinas), enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, enfermedades hematológicas (trombocitopenia, neutropenia, agranulocitosis, leucopenia, anemia aplásica idiopática y aplásica, anemia macrocítica, anemia por deficiencia de ácido fólico), deficiencia de G6PD, asma (intrínseca y alérgica), acetilación lenta, obstrucción de las vías urinarias, piouréter, enfermedad por depósito de glucógeno, cistinuria, galactosemia y sobreinfección.
- **Interacciones Farmacológicas**: se identificaron 82 interacciones en total; las 20 listadas son de nivel moderado. Destacan los antidiabéticos (riesgo de hipoglucemia): clorpropamida, glimepirida, glipizida, gliburida, tolazamida, repaglinida, nateglinida y múltiples insulinas (aspart, degludec, detemir, glargina, glulisina, lispro, humana en varias presentaciones). También se reportan balsalazida, picosulfato y naltrexona.

No se dispone de advertencias del prospecto; se recomienda consultarlo.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en la similitud de clase de las sulfonamidas y en literatura indirecta, sin ensayos clínicos ni estudios que evalúen la sulfadiazina sola en neumocistosis. Además, existe una alternativa estándar bien establecida (trimetoprima-sulfametoxazol).

<!-- review:begin co-lic-20261105-sulfadiazine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y existe una alternativa estándar bien establecida (trimetoprima-sulfametoxazol)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulfadiazine-1 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), pendiente y bloqueante para el cribado de seguridad
- Confirmar el mecanismo de acción en DrugBank
- Estudios preclínicos o clínicos que evalúen directamente la sulfadiazina frente a *Pneumocystis*
- Plan de monitoreo hematológico, renal y hepático, y control de interacciones con antidiabéticos

<!-- review:begin co-lic-20261105-sulfadiazine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la viabilidad comercial dado el registro cancelado y la ausencia de ventaja sobre el tratamiento estándar / Plan de monitoreo hematológico, renal y hepático, y control de interacciones con antidiabéticos" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulfadiazine-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Evaluar la viabilidad comercial dado el registro cancelado y la ausencia de ventaja sobre el tratamiento estándar" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

