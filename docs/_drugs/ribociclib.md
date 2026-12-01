---
layout: default
title: Ribociclib
parent: Evidencia Moderada (L3-L4)
nav_order: 556
evidence_level: L4
indication_count: 4
last_modified_at: 2026-11-24
description: "Ribociclib: nueva indicación predicha, Leucemia mieloide (nivel de evidencia L4). Indicación original: RIBOCICLIB"
monitor_inn: "ribociclib"
predicted_indications: ["myeloid leukemia", "thrombocytopenia", "marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets"]
---

# Ribociclib
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **4** 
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

## Ribociclib: De su Registro Original a Leucemia Mieloide
{: .text-alpha }

## Resumen en Una Frase

Ribociclib (Kisqali) es un inhibidor de CDK4/6 registrado en Colombia bajo el nombre de su principio activo; en la literatura se utiliza en cáncer de mama avanzado con receptores hormonales positivos (HR+/HER2-).
El modelo TxGNN predice que podría ser efectivo para **leucemia mieloide**, pero actualmente no hay ensayos clínicos registrados y solo **1 publicación** preclínica (in vitro) respalda de forma indirecta esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | RIBOCICLIB (el registro sanitario no detalla la indicación en texto) |
| Nueva Indicación Predicha | Leucemia mieloide |
| Puntaje de Predicción TxGNN | 0.9935 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ribociclib (traducción no oficial): «El ribociclib es un inhibidor de las cinasas dependientes de ciclinas (CDK) 4 y 6. Estas cinasas se activan al unirse a las ciclinas D y se encuentran aguas abajo de vías de señalización que conducen a la progresión del ciclo celular y a la proliferación celular.» Texto original en inglés: "Ribociclib is an inhibitor of cyclin-dependent kinase (CDK) 4 and 6. These kinases are activated upon binding to D-cyclins and are downstream of signaling pathways which lead to cell cycle progression and cellular proliferation." ([DailyMed: Kisqali (ribociclib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aaeaef94-f3f5-4367-8ea2-b181d7be2da8), versión del 2026-07-01; consultado el 2026-11-19). Según la información conocida, ribociclib es un inhibidor selectivo de las quinasas dependientes de ciclina 4 y 6 (CDK4/6), cuya eficacia se ha documentado en cáncer de mama HR+/HER2-, y mecanísticamente podría ser aplicable a neoplasias en las que el ciclo celular esté desregulado, como las mieloides.

La inhibición de CDK4/6 es biológicamente plausible en neoplasias mieloides, donde la desregulación del ciclo celular es frecuente. Un estudio preclínico de 2020 (PMID 32560251) sugiere que los inhibidores de CDK4/6 pueden actuar sobre la resistencia farmacocinética en células de leucemia mieloide aguda (LMA), asociada a la sobreexpresión de los transportadores ABCB1 y ABCG2.

Sin embargo, la evidencia es **indirecta y solo preclínica**. El puntaje de 0.9935 es una predicción computacional del modelo TxGNN (deep learning), no una confirmación clínica, y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Además, el segundo artículo recuperado (PMID 41641105) es un reporte de caso de adenocarcinoma vulvar y no guarda relación con la leucemia mieloide.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [32560251](https://pubmed.ncbi.nlm.nih.gov/32560251/) | 2020 | Preclínico (in vitro) | Cancers | Los inhibidores de CDK4/6 podrían contrarrestar la resistencia farmacocinética (transportadores ABCB1/ABCG2 y enzimas reductoras de carbonilo) en células de LMA |

Nota: el segundo resultado recuperado (PMID 41641105, reporte de caso de adenocarcinoma vulvar) no es relevante para esta indicación y se excluye de la tabla.

<!-- review:begin co-lic-20261105-ribociclib-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro sanitario (titular: Novartis Pharma A.G.) figura como cancelado, por lo que actualmente no hay registro vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ribociclib-2 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20115059 | KISQALI 200 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | RIBOCICLIB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de CDK4/6) |
| Riesgo de Mielosupresión | Alto a medio: la literatura recuperada describe neutropenia, leucopenia y trombocitopenia como toxicidades hematológicas frecuentes de los inhibidores de CDK4/6 |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Ítems de Monitoreo | Hemograma con diferencial (incluido recuento de plaquetas), función hepática y renal; consultar el prospecto para otros parámetros (p. ej., ECG) |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 579 interacciones potenciales. Entre las de mayor gravedad (nivel Mayor) figuran **claritromicina** y **dolasetrón**. Otras de nivel Moderado incluyen famotidina, hidrocortisona, metformina, pioglitazona, alosetrón, loperamida, aprepitant, dexametasona, betametasona, budesonida, cimetidina y saxagliptina, entre otras.
- **Perfil hematológico**: la literatura documenta mielosupresión (neutropenia, trombocitopenia) con ribociclib, lo cual es especialmente relevante en una enfermedad hematológica como la leucemia mieloide, donde la médula ya está comprometida.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en un estudio preclínico in vitro (nivel L4) sin ensayos clínicos registrados. Además, la toxicidad hematológica de ribociclib exige cautela en neoplasias mieloides.

<!-- review:begin co-lic-20261105-ribociclib-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se apoya solo en un estudio preclínico in vitro (nivel L4) sin ensayos clínicos registrados, y el producto no tiene registro sanitario vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ribociclib-3 -->

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción y su relación con la biología de la leucemia mieloide
- Estudios preclínicos adicionales (in vitro e in vivo) y, de ser favorables, un ensayo clínico temprano en leucemia mieloide
- Revisión del prospecto de INVIMA (advertencias y contraindicaciones) y evaluación de seguridad hematológica

<!-- review:begin co-lic-20261031-ribociclib-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Revisión del prospecto de INVIMA (advertencias y contraindicaciones) y evaluación de seguridad hematológica / Aclarar la situación regulatoria en Colombia (registro cancelado)" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-ribociclib-1 -->

---

### Nota sobre las demás predicciones

Las otras tres predicciones del modelo (trombocitopenia, macrotrombocitopenia con insuficiencia mitral y trombocitopenia hereditaria con plaquetas normales) tienen puntajes de 0.9907 a 0.9927, pero no son terapéuticamente plausibles. La trombocitopenia es un efecto adverso conocido de ribociclib por supresión de los progenitores hematopoyéticos, por lo que su uso para tratarla sería contradictorio y potencialmente dañino. La recomendación para todas ellas es **Hold** (nivel L4 para trombocitopenia y L5 para las dos condiciones raras, sin evidencia clínica ni bibliográfica).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria en Colombia (registro cancelado)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "El único registro sanitario (titular: Novartis Pharma A.G.) figura como cancelado, por lo que actualmente no hay registro vigente en Colombi" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el producto no tiene registro sanitario vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Kisqali (ribociclib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aaeaef94-f3f5-4367-8ea2-b181d7be2da8) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

