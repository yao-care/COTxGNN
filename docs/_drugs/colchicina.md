---
layout: default
title: Colchicina
parent: Solo Predicción del Modelo (L5)
nav_order: 225
evidence_level: L5
indication_count: 2
drugbank_id: DB01394
monitor_inn: "Colchicine"
predicted_indications: ["Plasmodium falciparum malaria", "dermatofibrosarcoma protuberans"]
last_modified_at: 2026-12-22
description: "Colchicina: nueva indicación predicha, Malaria por Plasmodium falciparum (Plasmodium falciparum malaria) (nivel de evidencia L5). Indicación original: COLCHICINA"
---

# Colchicina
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

## Colchicina: Malaria por Plasmodium falciparum (Plasmodium falciparum malaria)
{: .text-alpha }

## Resumen en Una Frase

Colchicina es un fármaco que inhibe la polimerización de los microtúbulos y que cuenta con registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para **Malaria por Plasmodium falciparum (Plasmodium falciparum malaria)**,
pero actualmente solo hay **2 publicaciones preclínicas** indirectas y **ningún ensayo clínico** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | COLCHICINA |
| Nueva Indicación Predicha | Malaria por Plasmodium falciparum (Plasmodium falciparum malaria) |
| Puntaje de Predicción TxGNN | 0.9960 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 6) |
| Número de Registros Sanitarios | 6 (vigentes: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Colchicina es un inhibidor de la polimerización de los microtúbulos. La alteración de los microtúbulos es un mecanismo antiparasitario plausible, y la literatura compilada para este informe relaciona los microtúbulos con la biología de *P. falciparum*. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Colchicina (traducción no oficial): «Se ha postulado que la eficacia de la colchicina como tratamiento de la gota se debe a su capacidad para bloquear las respuestas inflamatorias mediadas por neutrófilos inducidas por los cristales de urato monosódico en el líquido sinovial. La colchicina altera la polimerización de la β-tubulina en microtúbulos, lo que impide la activación, la desgranulación y la migración de los neutrófilos a los sitios de inflamación.» Texto original en inglés: "Colchicine’s effectiveness as a treatment for gout has been postulated to be due to its ability to block neutrophil-mediated inflammatory responses induced by monosodium urate crystals in synovial fluid. Colchicine disrupts the polymerization of β-tubulin into microtubules, thereby preventing the activation, degranulation, and migration of neutrophils to sites of inflammation." ([DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2), versión del 2026-10-16; consultado el 2026-12-21).

La evidencia disponible es indirecta. El estudio con PMID 7511206 describe que la expresión del gen plasmodial pfmdr1 en células de mamífero modifica la susceptibilidad a la cloroquina; se trata de una interacción con transportadores de resistencia a múltiples fármacos y no demuestra eficacia antipalúdica de la colchicina. El estudio con PMID 23505424 trata sobre la curcumina y la alteración de los microtúbulos de *P. falciparum*, de modo que la colchicina sería, como mucho, un comparador mecanístico.

Ninguno de los estudios citados evalúa directamente la colchicina en malaria. Por ello, el puntaje de 0,9960 es únicamente una predicción computacional, y el nivel de evidencia se establece en L5. Además, la colchicina tiene un margen terapéutico estrecho y no se dispone de datos de eficacia ni de seguridad en pacientes con malaria.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7511206](https://pubmed.ncbi.nlm.nih.gov/7511206/) | 1994 | In vitro / preclínico | Molecular and Cellular Biology | La expresión del gen pfmdr1 de *P. falciparum* en células de mamífero se asocia con mayor susceptibilidad a la cloroquina; estudio de transportadores, sin evidencia de eficacia antipalúdica de la colchicina |
| [23505424](https://pubmed.ncbi.nlm.nih.gov/23505424/) | 2013 | In vitro / preclínico | PLoS One | La curcumina altera los microtúbulos de *P. falciparum*; compuesto distinto, la colchicina sería solo un comparador mecanístico |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19931153 | COLCHICINA 0.5 MG. TABLETAS | TABLETA | COLCHICINA | Vigente |
| 19948217 | COLCHICINA 0.5 MG TABLETAS | TABLETA | COLCHICINA | Vigente |
| 20010760 | COLCHICINA TABLETAS 0.5 MG | TABLETA | COLCHICINA | Vigente |
| 20055858 | COLCHICINA 0.5 MG TABLETAS | TABLETA | COLCHICINA | Vigente |
| 20253882 | SOVUSTA® | TABLETA | COLCHICINA | Vigente |

Se muestran 5 de 6 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Se muestran 5 de los 6 registros sanitarios vigentes.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en un puntaje computacional alto y en estudios preclínicos indirectos, sin ensayos clínicos ni estudios que evalúen la colchicina directamente en malaria. Además, su margen terapéutico estrecho exige cautela.

**Para avanzar se necesita:**
- Estudios in vitro de actividad de la colchicina contra *P. falciparum* y su índice de selectividad
- Datos detallados del mecanismo de acción
- Información de seguridad del prospecto (advertencias y contraindicaciones) obtenida de INVIMA
- Evaluación de la ventana terapéutica y de la toxicidad a dosis potencialmente antipalúdicas

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

