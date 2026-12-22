---
layout: default
title: Itraconazol
parent: Solo Predicción del Modelo (L5)
nav_order: 468
evidence_level: L5
indication_count: 1
drugbank_id: DB01167
monitor_inn: "Itraconazole"
predicted_indications: ["pneumocystosis"]
last_modified_at: 2026-12-22
description: "Itraconazol: nueva indicación predicha, Neumocistosis (pneumocystosis) (nivel de evidencia L5). Indicación original: SECNIDAZOL"
---

# Itraconazol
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

## Itraconazol: Neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Itraconazol es un antifúngico de la clase de los triazoles, comercializado en Colombia en varias presentaciones orales.
El modelo TxGNN predice que podría ser efectivo para **Neumocistosis (pneumocystosis)**,
pero actualmente **no hay ensayos clínicos** registrados y ninguna de las publicaciones compiladas estudia directamente esta enfermedad con itraconazol.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | SECNIDAZOL; ITRACONAZOL; FLUCONAZOL |
| Nueva Indicación Predicha | Neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Itraconazol (traducción no oficial): «El itraconazol es un fármaco antifúngico azólico. […] Los estudios in vitro han demostrado que el itraconazol inhibe la 14 C-desmetilación del ergosterol dependiente del citocromo P450, que es un componente vital de las membranas celulares fúngicas.» Texto original en inglés: "Itraconazole is an azole antifungal drug. […] In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent, 14 C-demethylation of ergosterol, which is a vital component of fungal cell membranes." ([DailyMed: Tolsura (itraconazole) prescribing information, Mayne Pharma Commercial LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=306352d1-9d5a-49ad-b72d-893b99546861), versión del 2025-04-23; consultado el 2026-12-21). Según la información conocida, itraconazol pertenece a la clase de los antifúngicos triazólicos, que inhiben la síntesis de ergosterol de la membrana fúngica, y su uso se ha descrito en infecciones fúngicas sistémicas y profilaxis en pacientes inmunodeprimidos.

*Pneumocystis* es un hongo oportunista que causa neumonía en personas con inmunodeficiencia (por ejemplo, VIH, trasplante o neutropenia). Esta relación de contexto clínico con las infecciones fúngicas profilácticas podría explicar la señal del modelo. Sin embargo, el ergosterol no es el componente principal de la membrana de *Pneumocystis*, por lo que la aplicabilidad mecanística es incierta y no está respaldada por los datos disponibles.

Cabe señalar que las publicaciones recuperadas hablan de infecciones fúngicas e infecciones oportunistas en general, no de itraconazol para neumocistosis. Por ello la predicción debe considerarse una hipótesis sin confirmación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna publicación estudia directamente el uso de itraconazol en neumocistosis. Se listan las más cercanas (revisiones y estudios sobre infecciones fúngicas/oportunistas en inmunodeprimidos):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | ECA (fase III) | HIV Medicine | Estudio doble ciego, controlado con placebo, de itraconazol en cápsulas para prevenir infecciones fúngicas profundas en pacientes con VIH |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Revisión | BMJ Clinical Evidence | Profilaxis primaria y secundaria de infecciones oportunistas en VIH |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revisión | Drugs | Terapia y profilaxis de infecciones protozoarias sistémicas, incluida *Pneumocystis carinii* |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Revisión | Clinical Infectious Diseases | Profilaxis antimicrobiana en neutropenia febril; el trimetoprima-sulfametoxazol previene la neumonía por *Pneumocystis* |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Revisión | Current Clinical Topics in Infectious Diseases | Profilaxis y tratamiento de infecciones en receptores de trasplante de médula ósea |
| [17897080](https://pubmed.ncbi.nlm.nih.gov/17897080/) | 2007 | Revisión | Mini Reviews in Medicinal Chemistry | Avances en agentes antifúngicos, incluidos nuevos triazoles |
| [31175479](https://pubmed.ncbi.nlm.nih.gov/31175479/) | 2019 | Consenso de expertos | European Journal of Clinical Microbiology & Infectious Diseases | Recomendaciones de diagnóstico in vitro en VIH avanzado y enfermedades fúngicas graves |
| [30114999](https://pubmed.ncbi.nlm.nih.gov/30114999/) | 2018 | Reporte de caso | International Journal of STD & AIDS | Histoplasmosis diseminada en VIH avanzado tratada con itraconazol de mayor biodisponibilidad |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19942227 | ALBISEC® | CAPSULA DURA | SECNIDAZOL | Vigente |
| 19999657 | ITROL® | CAPSULA DURA | ITRACONAZOL | Vigente |
| 20063322 | ALBISEC ONE® | TABLETA RECUBIERTA | ITRACONAZOL | Vigente |
| 20095994 | FUNGITRAL® 1G/100 ML | SOLUCION ORAL | ITRACONAZOL | Vigente |
| 20122550 | ITRACONAZOL 10 MG/ ML | SOLUCION ORAL | ITRACONAZOL | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo: no hay ensayos clínicos y ningún estudio citado evalúa itraconazol en neumocistosis, por lo que el nivel de evidencia es L5. Además, faltan los datos de seguridad del prospecto y del mecanismo de acción.

**Para avanzar se necesita:**
- Obtener y revisar las advertencias y contraindicaciones del prospecto en INVIMA
- Completar los datos del mecanismo de acción y evaluar su plausibilidad frente a *Pneumocystis*
- Revisión sistemática de la literatura sobre itraconazol en neumocistosis y comparación con los tratamientos de referencia (p. ej., trimetoprima-sulfametoxazol)
- Evaluar interacciones farmacológicas, ya que no hay datos disponibles
- Si hay señal favorable, diseñar estudios preclínicos o ensayos exploratorios antes de considerar su uso

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tolsura (itraconazole) prescribing information, Mayne Pharma Commercial LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=306352d1-9d5a-49ad-b72d-893b99546861) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

