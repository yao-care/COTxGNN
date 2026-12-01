---
layout: default
title: Fulvestrant
parent: Evidencia Moderada (L3-L4)
nav_order: 304
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-24
description: "Fulvestrant: nueva indicación predicha, Infección por VIH (HIV infectious disease) (nivel de evidencia L4). Indicación original: FLUVESTRANT"
monitor_inn: "FULVESTRANT"
predicted_indications: ["HIV infectious disease", "multiple endocrine neoplasia", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "rheumatoid arthritis", "acne (disease)", "brachydactyly-syndactyly syndrome", "hemoglobinopathy", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Fulvestrant
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **10** 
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

## Fulvestrant: De Indicación Registrada (texto "FLUVESTRANT") a Infección por VIH
{: .text-alpha }

## Resumen en Una Frase

Fulvestrant es un antagonista y degradador del receptor de estrógenos, utilizado en cáncer de mama con receptores hormonales positivos. En Colombia, el texto de indicación de sus registros sanitarios figura únicamente como "FLUVESTRANT" (un error de transcripción del nombre del fármaco).
El modelo TxGNN predice que podría ser efectivo para **infección por VIH** (enfermedad infecciosa), pero actualmente **no hay ensayos clínicos** y solo **2 publicaciones** relacionadas, una de ellas preclínica in vitro y la otra sobre otro retrovirus (HTLV-1), por lo que la evidencia es muy limitada.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | FLUVESTRANT (texto del registro INVIMA, sin una indicación clínica descrita) |
| Nueva Indicación Predicha | Infección por VIH (HIV infectious disease) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 9 de 10) |
| Número de Registros Sanitarios | 10 (vigentes: 9) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fulvestrant (traducción no oficial): «Muchos cánceres de mama tienen receptores de estrógeno (ER) y el crecimiento de estos tumores puede ser estimulado por el estrógeno. El fulvestrant es un antagonista del receptor de estrógeno que se une al receptor de estrógeno de manera competitiva con una afinidad comparable a la del estradiol y regula a la baja la proteína ER en las células de cáncer de mama humano.» Texto original en inglés: "Many breast cancers have estrogen receptors (ER) and the growth of these tumors can be stimulated by estrogen. Fulvestrant is an estrogen receptor antagonist that binds to the estrogen receptor in a competitive manner with affinity comparable to that of estradiol and downregulates the ER protein in human breast cancer cells." ([DailyMed: Cligavyx (fulvestrant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e20d8ca3-8837-4003-8b01-1ebec342062a), versión del 2026-10-16; consultado el 2026-11-19). Según la información conocida, fulvestrant es un antagonista del receptor de estrógenos alfa (ERα) que además favorece su degradación, y su eficacia en cáncer de mama con receptores hormonales positivos está bien establecida. Esta descripción proviene del conocimiento general del fármaco y no de los datos compilados.

El vínculo con el VIH es indirecto. El ERα se expresa en los linfocitos T CD4+ y se ha planteado que podría influir en la transcripción y la latencia del VIH. Un estudio de 2026 evaluó cómo interactúan los ligandos del ERα (incluido fulvestrant) y los agentes reversores de latencia en estas células. Esto sugiere que fulvestrant podría modular la reversión de la latencia viral, pero se trata de evidencia preclínica in vitro, sin datos en humanos.

La otra publicación identificada trata sobre la mielopatía asociada a HTLV-1, un retrovirus distinto del VIH, por lo que no constituye evidencia directa. La relación entre la indicación original (oncología hormonal) y la nueva (infección viral) es por tanto débil: la puntuación proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [42430506](https://pubmed.ncbi.nlm.nih.gov/42430506/) | 2026 | Estudio preclínico in vitro | JCI Insight | Evalúa el efecto del estrógeno, de fulvestrant y de los agentes reversores de latencia del VIH sobre el ERα en linfocitos T CD4+; apunta a un posible papel del ER en la latencia del VIH |
| [40343334](https://pubmed.ncbi.nlm.nih.gov/40343334/) | 2025 | Análisis ómico multicohorte | Research Square | Estudio de mecanismos y dianas terapéuticas en la mielopatía asociada a HTLV-1; es un retrovirus distinto y no aporta evidencia directa sobre el VIH |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19955642 | FASLODEX® 250 MG / 5 ML | SOLUCION INYECTABLE | FLUVESTRANT | Vigente |
| 20118041 | ERANFU® SOLUCION INYECTABLE 250 MG/5 ML. | SOLUCION INYECTABLE | FLUVESTRANT | Vigente |
| 20132157 | FULVESTRANT 250 MG/5ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | FLUVESTRANT | Vigente |
| 20177494 | FURETRANT® | SOLUCION INYECTABLE | FLUVESTRANT | Vigente |
| 20190314 | FULVESANT® 250 MG/5 ML | SOLUCION INYECTABLE | FLUVESTRANT | Vigente |

Se muestran 5 de 10 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal (antagonista y degradador del receptor de estrógenos); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Bajo en general; sin embargo, el grafo de conocimiento lista la trombocitopenia entre las enfermedades contraindicadas, por lo que se recomienda precaución |
| Clasificación de Emetogenicidad | Baja |
| Ítems de Monitoreo | Hemograma con recuento de plaquetas, función hepática, parámetros de coagulación |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Contraindicaciones señaladas por el grafo de conocimiento** (aristas fármaco-enfermedad de PrimeKG, no texto del prospecto): enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia y trastornos de la coagulación sanguínea.
- **Interacciones farmacológicas**: se identificaron 92 posibles interacciones, todas con nivel de gravedad desconocido. Entre las principales figuran warfarina (relevante por el riesgo hemorrágico, dado que se administra por vía intramuscular), metformina, simvastatina, ácido acetilsalicílico, dexametasona, prednisona, omeprazol, pantoprazol, ondansetrón y morfina.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para VIH tiene un puntaje alto en el modelo, pero solo cuenta con un estudio preclínico in vitro y sin ensayos clínicos, lo que corresponde a un nivel de evidencia L4. Además, la indicación registrada está mal transcrita.

<!-- review:begin co-lic-20261105-fulvestrant-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los registros sanitarios en Colombia están cancelados y la indicación registrada está mal transcrita." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-fulvestrant-1 -->

**Para avanzar se necesita:**
- Datos de mecanismo de acción confirmados, por ejemplo mediante consulta a DrugBank.
- Estudios preclínicos adicionales (in vitro e in vivo) sobre fulvestrant y la latencia del VIH, con replicación independiente.
- Obtener y revisar el prospecto de INVIMA para completar las advertencias y contraindicaciones, ya que esta brecha impide avanzar al tamizaje de seguridad.
- Aclarar la situación regulatoria en Colombia.
- Evaluar si el posible efecto de reversión de latencia tiene sentido clínico, pues el bloqueo estrogénico podría tener efectos inmunológicos no deseados.

<!-- review:begin co-lic-20261105-fulvestrant-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria en Colombia, dado que ambos registros están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-fulvestrant-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "los registros sanitarios en Colombia están cancelados y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que ambos registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cligavyx (fulvestrant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e20d8ca3-8837-4003-8b01-1ebec342062a) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

