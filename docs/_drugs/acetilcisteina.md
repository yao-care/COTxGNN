---
layout: default
title: Acetilcisteina
parent: Evidencia Alta (L1-L2)
nav_order: 26
evidence_level: L2
indication_count: 10
drugbank_id: DB06151
monitor_inn: "Acetylcysteine"
predicted_indications: ["thrombotic disease", "closed-angle glaucoma", "nasal cavity disease", "dry eye syndrome", "pharyngitis", "acute laryngopharyngitis", "tracheal disease", "transient ischemic attack (disease)", "laryngotracheitis", "angle-closure glaucoma"]
last_modified_at: 2026-12-22
description: "Acetilcisteina: nueva indicación predicha, Enfermedad trombótica (thrombotic disease) (nivel de evidencia L2). Indicación original: ACETILCISTEINA"
---

# Acetilcisteina
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **10** 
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

## Acetilcisteina: Enfermedad trombótica (thrombotic disease)
{: .text-alpha }

## Resumen en Una Frase

La acetilcisteína es un mucolítico y antioxidante de uso conocido en Colombia, con múltiples registros sanitarios vigentes.
El modelo TxGNN predice que podría ser efectiva para **enfermedad trombótica (thrombotic disease)**,
con **7 ensayos clínicos** y **20 publicaciones** recuperadas; sin embargo, los ensayos se centran en microangiopatías trombóticas y trombocitopenia inmune, no en la enfermedad trombótica en general.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ACETILCISTEINA; COMBINACIONES |
| Nueva Indicación Predicha | Enfermedad trombótica (thrombotic disease) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L2 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 15 de 16) |
| Número de Registros Sanitarios | 16 (vigentes: 15) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acetilcisteina (traducción no oficial): «Se ha demostrado que la acetilcisteína reduce la extensión de la lesión hepática tras una sobredosis de paracetamol. Las dosis de paracetamol de 150 mg/kg o superiores se han asociado con hepatotoxicidad. Probablemente, la acetilcisteína protege el hígado al mantener o restablecer los niveles de glutatión, o al actuar como sustrato alternativo para la conjugación con el metabolito reactivo del paracetamol y, por tanto, para su destoxificación.» Texto original en inglés: "Acetylcysteine has been shown to reduce the extent of liver injury following acetaminophen overdose. Acetaminophen doses of 150 mg/kg or greater have been associated with hepatotoxicity. Acetylcysteine probably protects the liver by maintaining or restoring the glutathione levels, or by acting as an alternate substrate for conjugation with, and thus detoxification of, the reactive metabolite of acetaminophen." ([DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39), versión del 2025-04-30; consultado el 2026-12-22). Según la información conocida, la acetilcisteína (N-acetilcisteína, NAC) es un compuesto tiol con acción mucolítica y antioxidante, utilizado ampliamente como mucolítico.

La literatura recuperada propone un vínculo plausible: en la púrpura trombótica trombocitopénica (PTT), la NAC podría reducir la actividad del factor von Willebrand (VWF) y favorecer su escisión por ADAMTS13, lo que se ha explorado en modelos preclínicos de ratón y babuino (PMID 28011677). Además, el estrés oxidativo y el factor tisular circulante se asocian a estados protrombóticos, como en la enfermedad renal crónica, donde un ensayo de Fase 2 evalúa precisamente este fenotipo.

Es importante precisar el alcance: los estudios abordan sobre todo la microangiopatía trombótica asociada a trasplante, la PTT y la trombocitopenia inmune. Esto respalda la dirección mecanística, pero no demuestra eficacia en enfermedad trombótica como categoría amplia.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03252925](https://clinicaltrials.gov/study/NCT03252925) | Fase 3 | Completado | 170 | Seguridad y eficacia de NAC en microangiopatía trombótica asociada a trasplante de progenitores hematopoyéticos |
| [NCT07279610](https://clinicaltrials.gov/study/NCT07279610) | Fase 2/3 | Activo, sin reclutar | 44 | Estudio de brazo único de NAC en microangiopatía trombótica asociada a trasplante |
| [NCT03636932](https://clinicaltrials.gov/study/NCT03636932) | Fase 2 | Completado | 40 | Estudio cruzado, doble ciego, controlado con placebo: NAC para reducir el fenotipo trombótico en insuficiencia renal |
| [NCT04368598](https://clinicaltrials.gov/study/NCT04368598) | Fase 2 | Desconocido | 44 | Dexametasona a dosis altas más acetilcisteína en trombocitopenia inmune de reciente diagnóstico |
| [NCT03460808](https://clinicaltrials.gov/study/NCT03460808) | Fase 1/2 | Desconocido | 200 | Atorvastatina, acetilcisteína y danazol en trombocitopenia inmune resistente o recaída |
| [NCT05551624](https://clinicaltrials.gov/study/NCT05551624) | Fase 1 temprana | Completado | 15 | Atorvastatina y NAC sobre el recuento de plaquetas en trombocitopenia inmune |
| [NCT01808521](https://clinicaltrials.gov/study/NCT01808521) | Fase 1 temprana | Completado | 3 | Estudio piloto de NAC intravenosa en sospecha de púrpura trombótica trombocitopénica |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41977015](https://pubmed.ncbi.nlm.nih.gov/41977015/) | 2026 | Revisión sistemática | Journal of Clinical Medicine | Revisión sistemática y valoración crítica de la NAC en PTT |
| [28011677](https://pubmed.ncbi.nlm.nih.gov/28011677/) | 2017 | Preclínico | Blood | NAC en modelos de ratón y babuino de PTT |
| [33540569](https://pubmed.ncbi.nlm.nih.gov/33540569/) | 2021 | Revisión | Journal of Clinical Medicine | Fisiopatología, diagnóstico y manejo de la PTT |
| [28416507](https://pubmed.ncbi.nlm.nih.gov/28416507/) | 2017 | Revisión | Blood | PTT como microangiopatía trombótica por déficit de ADAMTS13 |
| [32614622](https://pubmed.ncbi.nlm.nih.gov/32614622/) | 2021 | Revisión | Platelets | Nuevas estrategias antiplaquetarias dirigidas a VWF y GPIb |
| [26637782](https://pubmed.ncbi.nlm.nih.gov/26637782/) | 2015 | Revisión | Hematology (ASH Education Program) | Tratamiento de la PTT más allá del recambio plasmático |
| [29439952](https://pubmed.ncbi.nlm.nih.gov/29439952/) | 2018 | Preclínico | Blood | Paraoxonasa-2 regula la activación de la coagulación mediante factor tisular endotelial |
| [36410267](https://pubmed.ncbi.nlm.nih.gov/36410267/) | 2022 | Revisión | Journal of Infection and Public Health | NAC en COVID-19, con estado protrombótico y estrés oxidativo |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19904497 | FLUIMUCIL® 2% | JARABE | ACETILCISTEINA | Vigente |
| 19929593 | AFLUX JARABE LISTO | SOLUCION ORAL | ACETILCISTEINA | Vigente |
| 19969414 | ACETILCISTEINA600 MG SOBRES POR 1.5 G | GRANULOS | ACETILCISTEINA | Vigente |
| 19970253 | RINOFLUIMUCIL ® SOLUCION NASAL | SOLUCIONNASAL | ACETILCISTEINA | Vigente |
| 20003535 | ZIFLUVIS 600 MG | GRANULOS | ACETILCISTEINA | Vigente |

Se muestran 5 de 16 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo de Fase 3 completado en microangiopatía trombótica asociada a trasplante, además de varios ensayos de Fase 2 y estudios preclínicos en PTT. La evidencia es alentadora pero se refiere a condiciones trombóticas específicas, no a la enfermedad trombótica en general, y los resultados de eficacia no están resumidos en los datos disponibles. Se asigna L2 de forma prudente, ya que solo hay un ensayo de Fase 3 completado y no se documentan dos ECA de Fase 3.

**Para avanzar se necesita:**
- Resultados publicados de eficacia y seguridad de NCT03252925 y NCT03636932
- Delimitar la población objetivo (microangiopatía trombótica asociada a trasplante, PTT u otra) en lugar de enfermedad trombótica en general
- Datos del mecanismo de acción y advertencias y contraindicaciones del prospecto de INVIMA
- Evaluar la vía de administración (la evidencia en PTT usa NAC intravenosa) frente a las presentaciones comercializadas en Colombia

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

