---
layout: default
title: Itraconazole
parent: Solo Predicción del Modelo (L5)
nav_order: 361
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Itraconazole: nueva indicación predicha, Neumocistosis (nivel de evidencia L5). Indicación original: ITRACONAZOL"
monitor_inn: "Itraconazole"
predicted_indications: ["pneumocystosis"]
---

# Itraconazole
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

## Itraconazol: De Indicación Original (ITRACONAZOL, sin detalle) a Neumocistosis
{: .text-alpha }

## Resumen en Una Frase

Itraconazol es un antifúngico azólico, registrado en Colombia bajo el nombre ITRACONAZOL en solución oral.
El modelo TxGNN predice que podría ser efectivo para **neumocistosis**, con un puntaje alto (0.9934), pero **sin ensayos clínicos** registrados y con **20 publicaciones** de apoyo indirecto, ninguna que demuestre eficacia contra *Pneumocystis*.

<!-- review:begin co-lic-20261105-itraconazole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Itraconazol es un antifúngico azólico, registrado en Colombia bajo el nombre ITRACONAZOL en solución oral (los dos registros sanitarios están cancelados)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-itraconazole-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ITRACONAZOL (el registro no detalla la indicación) |
| Nueva Indicación Predicha | Neumocistosis |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 6) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Itraconazole (traducción no oficial): «Los estudios in vitro han demostrado que el itraconazol inhibe la síntesis de ergosterol dependiente del citocromo P450; el ergosterol es un componente vital de las membranas celulares de los hongos.» Texto original en inglés: "In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent synthesis of ergosterol, which is a vital component of fungal cell membranes." ([DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0), versión del 2026-07-13; consultado el 2026-11-19). Según el conocimiento farmacológico general, itraconazol inhibe la lanosterol 14-alfa-desmetilasa fúngica (CYP51), bloqueando la síntesis de ergosterol de la membrana celular. Su eficacia en infecciones fúngicas sistémicas está bien establecida, aunque el registro local no detalla la indicación aprobada.

La relación con la neumocistosis es **débil**. *Pneumocystis jirovecii* es taxonómicamente un hongo, pero su membrana contiene muy poco ergosterol y depende sobre todo de colesterol y esteroles relacionados. Esto limita la plausibilidad de un mecanismo azólico, y los azoles no están establecidos como eficaces contra *Pneumocystis*.

El puntaje alto del modelo (0.9934) probablemente refleja la asociación de itraconazol con la clase antifúngica y su uso en los mismos contextos de infecciones oportunistas (VIH, trasplante, neutropenia), y no un mecanismo validado contra este patógeno. La predicción debe interpretarse con cautela.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Las publicaciones son en su mayoría revisiones y series de casos sobre infecciones oportunistas. Ninguna evalúa itraconazol como tratamiento de la neumocistosis. Se listan las más relevantes:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | ECA (fase III, doble ciego) | HIV Medicine | Itraconazol en cápsulas como profilaxis de infecciones fúngicas profundas en pacientes con VIH inmunodeficientes; no se evalúa específicamente *Pneumocystis* |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Revisión | Clin Pharmacokinet | Penetración de antifúngicos y otros antiinfecciosos en el líquido epitelial pulmonar |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Revisión | BMJ Clin Evid | Profilaxis primaria y secundaria de infecciones oportunistas en VIH |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Revisión | Clin Infect Dis | Profilaxis antimicrobiana en neutropenia febril; la prevención de neumonía por *Pneumocystis* se basa en trimetoprim-sulfametoxazol |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revisión | Drugs | Terapia y profilaxis de infecciones sistémicas por protozoos, incluido *Pneumocystis carinii* |
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Revisión | Semin Respir Infect | Infecciones tras trasplante de pulmón |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Revisión | Curr Clin Top Infect Dis | Profilaxis y tratamiento de infecciones en receptores de trasplante de médula ósea |
| [26036497](https://pubmed.ncbi.nlm.nih.gov/26036497/) | 2015 | Cohorte | Transplant Proc | Infecciones fúngicas invasivas tras trasplante renal en un solo centro |
| [36891307](https://pubmed.ncbi.nlm.nih.gov/36891307/) | 2023 | Reporte de caso | Front Immunol | Coinfección por *Talaromyces marneffei* y *P. jirovecii* en un niño con mutación de STAT1 |
| [2233233](https://pubmed.ncbi.nlm.nih.gov/2233233/) | 1990 | Serie de casos | Medicine | Histoplasmosis diseminada en SIDA: hallazgos clínicos, diagnóstico y tratamiento |

---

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

---

<!-- review:begin co-lf-20261225-itraconazole-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Itraconazole los datos contienen 7 registro(s): 6 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 3 |
| Forma farmacéutica | SOLUCION ORAL | 2 |
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | PROCAPS S.A. | 2 |
| Titular del registro | SUIPHAR INTERNATIONAL S.A | 1 |
| Titular del registro | SALUSPHARMA LABS S.A.S | 1 |
| Titular del registro | CLINICOS Y HOSPITALARIOS DE COLOMBIA S.A.S. | 1 |
| Titular del registro | ISDIN COLOMBIA SAS | 1 |
| Descripción ATC | ITRACONAZOL | 4 |
| Descripción ATC | SECNIDAZOL | 1 |
| Descripción ATC | FLUCONAZOL | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 6 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-itraconazole-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento de TxGNN (PrimeKG) asocia itraconazol con condiciones como síndrome de QT largo (incluido el familiar), torsades de pointes, insuficiencia cardíaca congestiva, cardiomiopatía (incluida la hipertrófica), cardiopatía isquémica y enfermedad arterial coronaria, enfermedad hepática y lesión hepática inducida por fármacos, enfermedad renal y función renal alterada, EPOC, neuropatía periférica, trastornos visuales y pérdida de audición, entre otras.
- **Interacciones farmacológicas**: se identificaron 100 interacciones en total; entre las muestras disponibles, las de nivel **mayor** son:
  - Loperamida
  - Triamcinolona
  - Budesonida

  Hay además interacciones moderadas (por ejemplo famotidina, ranitidina, omeprazol, rabeprazol, cimetidina, dexametasona, hidrocortisona, betametasona, aprepitant y alosetrón) y menores (por ejemplo metformina, pioglitazona y anfotericina B).

La información de advertencias y contraindicaciones del prospecto no está disponible; consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que respalden itraconazol contra la neumocistosis, y el fundamento mecanístico es débil porque *Pneumocystis* carece prácticamente de ergosterol. El puntaje alto del modelo parece reflejar una asociación de clase y de contexto clínico.

<!-- review:begin co-lic-20261105-itraconazole-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El puntaje alto del modelo parece reflejar una asociación de clase y de contexto clínico. Además, ambos registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-itraconazole-2 -->

**Para avanzar se necesita:**
- Estudios preclínicos o in vitro que demuestren actividad de itraconazol contra *Pneumocystis jirovecii*
- Datos del mecanismo de acción y comparación con la terapia estándar (trimetoprim-sulfametoxazol)
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones) para el cribado de seguridad
- Evaluar el estado regulatorio local
- Evaluar los riesgos cardiovasculares (QT largo) y las interacciones en la población objetivo (VIH, trasplante)

<!-- review:begin co-lic-20261105-itraconazole-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar el estado regulatorio local, ya que no hay registros vigentes" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-itraconazole-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "(los dos registros sanitarios están cancelados)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, ambos registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 6 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

