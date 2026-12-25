---
layout: default
title: Sulfadiazina
parent: Solo Predicción del Modelo (L5)
nav_order: 770
evidence_level: L5
indication_count: 2
drugbank_id: DB00359
monitor_inn: "Sulfadiazine"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-12-22
description: "Sulfadiazina: nueva indicación predicha, Neumocistosis (pneumocystosis) (nivel de evidencia L5). Indicación original: SULFADIAZINA"
---

# Sulfadiazina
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

## Sulfadiazina: Neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Sulfadiazina es un antibacteriano de la clase de las sulfonamidas que se comercializa en Colombia en tabletas de 500 mg.
El modelo TxGNN predice que podría ser efectivo para **Neumocistosis (pneumocystosis)**,
pero actualmente no hay ensayos clínicos registrados y la literatura compilada (**19 publicaciones**) no contiene ningún estudio clínico dirigido directamente a esta enfermedad con sulfadiazina.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | SULFADIAZINA |
| Nueva Indicación Predicha | Neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9939 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Sulfadiazina (traducción no oficial): «Las sulfonamidas sistémicas son agentes bacteriostáticos que tienen un espectro de actividad similar. Las sulfonamidas inhiben de forma competitiva la síntesis bacteriana de ácido fólico (ácido pteroilglutámico) a partir del ácido aminobenzoico. Las cepas resistentes son capaces de utilizar precursores del ácido fólico o ácido fólico preformado.» Texto original en inglés: "The systemic sulfonamides are bacteriostatic agents having a similar spectrum of activity. Sulfonamides competitively inhibit bacterial synthesis of folic acid (pteroylglutamic acid) from aminobenzoic acid. Resistant strains are capable of utilizing folic acid precursors or preformed folic acid." ([DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91), versión del 2024-09-24; consultado el 2026-12-21). Según el conocimiento general, las sulfonamidas como la sulfadiazina inhiben la síntesis bacteriana y de algunos protozoos/hongos del ácido fólico, una vía de la que depende también *Pneumocystis*.

Un estudio experimental en ratas inmunosuprimidas (Walzer et al., 1988) comparó inhibidores de la síntesis de folatos y reportó que las sulfonamidas, incluida la sulfadiazina, y la dapsona fueron muy activas contra *Pneumocystis carinii*. Esto es un apoyo mecanístico de tipo preclínico, pero no constituye evidencia en pacientes.

Otras publicaciones recopiladas mencionan sobre todo el uso de sulfadiazina (con pirimetamina) en toxoplasmosis, y el tratamiento estándar de la neumonía por *Pneumocystis* descrito en ellas es trimetoprima-sulfametoxazol, otro fármaco. Por ello, la relación con la nueva indicación sigue siendo principalmente una predicción del modelo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se listan las publicaciones más relevantes (ninguna es un ECA de sulfadiazina en neumocistosis).

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [3258144](https://pubmed.ncbi.nlm.nih.gov/3258144/) | 1988 | Estudio preclínico (ratas) | Antimicrob Agents Chemother | Sulfonamidas (incluida sulfadiazina) y dapsona fueron muy activas contra *P. carinii* en ratas inmunosuprimidas; añadir un inhibidor de DHFR no mejoró la eficacia |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Revisión | Am Fam Physician | Resume antiparasitarios; trimetoprima-sulfametoxazol para neumonía por *Pneumocystis*; sulfadiazina en combinación para malaria resistente |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revisión | Drugs | Terapia y profilaxis de infecciones protozoarias sistémicas, incluida *P. carinii* |
| [7909657](https://pubmed.ncbi.nlm.nih.gov/7909657/) | 1994 | Revisión | Ann Intern Med | Manejo de infecciones oportunistas asociadas al SIDA |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Revisión | Clin Pharm | Tratamiento de complicaciones infecciosas del SIDA, con la neumonía por *P. carinii* como la más frecuente |
| [2011633](https://pubmed.ncbi.nlm.nih.gov/2011633/) | 1991 | Revisión | Prim Care | Infecciones parasitarias en SIDA, incluida la neumonía por *P. carinii* |
| [7598298](https://pubmed.ncbi.nlm.nih.gov/7598298/) | 1995 | Estudio clínico | Ann Intern Med | Mantenimiento con sulfadiazina-pirimetamina dos veces por semana para prevenir recaída de encefalitis toxoplásmica en SIDA (otra enfermedad) |
| [21273373](https://pubmed.ncbi.nlm.nih.gov/21273373/) | 2011 | Estudio retrospectivo | J Med Microbiol | Epidemiología de la neumonía por *Pneumocystis* durante 50 años en China continental |
| [2958710](https://pubmed.ncbi.nlm.nih.gov/2958710/) | 1987 | Estudio clínico | N Engl J Med | Trimetrexato con leucovorina en 49 pacientes con SIDA y neumonía por *Pneumocystis* (otro fármaco) |
| [4537021](https://pubmed.ncbi.nlm.nih.gov/4537021/) | 1972 | Serie de casos | California Medicine | Problemas de diagnóstico y tratamiento en 24 casos de neumonía por *P. carinii* |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20077550 | LIMISULF® 500 MG TABLETAS | TABLETA | SULFADIAZINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-sulfadiazina-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Sulfadiazina los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | LIMINAL THERAPEUTICS S.A.S. | 1 |
| Descripción ATC | SULFADIAZINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-sulfadiazina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Entre la literatura compilada, una revisión sobre nefrotoxicidad de antiinfecciosos (PMID 9562233) describe que los efectos tubulo-obstructivos por precipitación del fármaco son un mecanismo conocido de lesión renal con sulfonamidas; conviene tenerlo en cuenta en el seguimiento de la función renal.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto (0,9939), pero ningún estudio citado evalúa directamente la sulfadiazina en neumocistosis; solo hay un estudio preclínico en ratas y revisiones generales. Faltan además los datos de seguridad del prospecto, por lo que no es posible avanzar todavía.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción del fármaco.
- Revisar la evidencia clínica directa de sulfadiazina frente a alternativas establecidas (trimetoprima-sulfametoxazol) en neumocistosis.
- Definir si existe interés clínico en un estudio comparativo o de viabilidad antes de continuar.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

