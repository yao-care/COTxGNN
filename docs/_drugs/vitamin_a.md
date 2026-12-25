---
layout: default
title: Vitamin A
parent: Solo Predicción del Modelo (L5)
nav_order: 663
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-23
description: "Vitamin A: nueva indicación predicha, Deficiencia congénita de protrombina (nivel de evidencia L5). Indicación original: Retinol (vitamina A)"
monitor_inn: "Vitamin A"
predicted_indications: ["congenital prothrombin deficiency", "biotin metabolic disease", "non-syndromic esophageal malformation", "injury", "cell proliferation disorder", "florid cemento-osseous dysplasia", "perinatal disease", "segmental odontomaxillary dysplasia", "disease by subcellular system affected", "radiation or chemically induced disorder"]
---

# Vitamin A
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Vitamina A: De Suplemento de Retinol a Deficiencia congénita de protrombina
{: .text-alpha }

## Resumen en Una Frase

La vitamina A (retinol) figura en los datos del INVIMA en varias formas, sobre todo cápsulas de retinol, y también soluciones orales, formas inyectables y una pomada.
El modelo TxGNN predice que podría ser efectivo para **enfermedad congénita por deficiencia de protrombina** (primera posición del ranking), pero sin ningún ensayo clínico ni publicación que lo respalde; la indicación con mayor soporte entre las candidatas es **enfermedad perinatal**, con **1 ensayo clínico** y **múltiples revisiones sistemáticas Cochrane** centradas en bebés prematuros de muy bajo peso.

<!-- review:begin co-lic-20261201f-vitamin_a-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "La vitamina A (retinol) está registrada en Colombia como suplemento en cápsulas de retinol (vitamina A)." Se corrigió la descripción de las formas farmacéuticas (revisión 2026-12-01): la frase se basaba solo en parte de los registros; se contrastó con todos los registros sanitarios de este principio activo en los datos del INVIMA (Código Único de Medicamentos, datos de 2026-03 y estado vigente). Las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201f-vitamin_a-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Retinol (vitamina A) |
| Nueva Indicación Predicha | Deficiencia congénita de protrombina (rank 1 del modelo) |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 (para la indicación principal); la candidata con más soporte, enfermedad perinatal, alcanza L1 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 16) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrados para este informe. Según la información conocida, la vitamina A es un micronutriente liposoluble cuyos metabolitos (retinoides) actúan sobre receptores nucleares RAR/RXR y regulan la diferenciación, la proliferación y la apoptosis celular, además de la visión, la inmunidad y la integridad del epitelio.

Para la indicación principal predicha, la deficiencia congénita de protrombina, la predicción **no parece tener sustento biológico**. Se trata de un trastorno genético de la coagulación cuya vía plausible es la síntesis de factores dependientes de la vitamina K, no de la vitamina A. El puntaje alto probablemente refleja cercanía en la red de conocimiento del modelo (por ser ambas vitaminas liposolubles) y no una relación terapéutica real.

Entre las demás candidatas, la más coherente es **enfermedad perinatal**. La vitamina A es necesaria para el desarrollo y la reparación del epitelio pulmonar, y los recién nacidos prematuros nacen con reservas bajas, lo que se asocia con displasia broncopulmonar. Otras candidatas (lesión, trastorno de proliferación celular, trastorno inducido por radiación o químicos) tienen una justificación general e indirecta, y varias (malformación esofágica, displasia cemento-ósea, displasia odontomaxilar segmentaria) no tienen evidencia alguna.

## Evidencia de Ensayos Clínicos

Para la indicación principal (deficiencia congénita de protrombina) no hay ensayos clínicos registrados. Los ensayos disponibles corresponden a otras candidatas:

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01203488](https://clinicaltrials.gov/study/NCT01203488) | Fase 1/2 | Completado | 807 | Vitamina A en dosis altas en recién nacidos de peso extremadamente bajo (401-1000 g), para evaluar supervivencia sin displasia broncopulmonar y riesgo de sepsis (candidata: lesión) |
| [NCT02102711](https://clinicaltrials.gov/study/NCT02102711) | N/A | Completado | 62 | Vitamina A oral en neonatos <1500 g para prevenir displasia broncopulmonar y retinopatía del prematuro (candidata: lesión) |
| [NCT01115478](https://clinicaltrials.gov/study/NCT01115478) | N/A | Completado | 2500 | Suplementación con zinc y/o vitamina A para reducir malaria placentaria y resultados adversos del embarazo (candidata: enfermedad perinatal; relevancia limitada) |
| [NCT04000789](https://clinicaltrials.gov/study/NCT04000789) | N/A | Desconocido | 96 | Gotas oftálmicas de vitamina A + vitamina E + hialuronato en retinopatía diabética (candidata: trastorno de proliferación celular; relevancia baja) |

## Evidencia de Literatura

Para la indicación principal no hay literatura disponible. Las publicaciones más relevantes de las demás candidatas son:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27552058](https://pubmed.ncbi.nlm.nih.gov/27552058/) | 2016 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Suplementación de vitamina A para prevenir mortalidad y morbilidad en recién nacidos de muy bajo peso |
| [21975731](https://pubmed.ncbi.nlm.nih.gov/21975731/) | 2011 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Versión previa de la misma revisión; vitamina A y enfermedad pulmonar crónica del prematuro |
| [17943744](https://pubmed.ncbi.nlm.nih.gov/17943744/) | 2007 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Actualización previa sobre morbilidad a corto y largo plazo en prematuros |
| [34105132](https://pubmed.ncbi.nlm.nih.gov/34105132/) | 2021 | Metaanálisis | J Spec Oper Med | Revisa la asociación entre vitamina A y riesgo de fractura ósea (señal de seguridad) |
| [31697447](https://pubmed.ncbi.nlm.nih.gov/31697447/) | 2019 | Revisión | Nutr Clin Pract | Papel de la vitamina A y los retinoides en la cicatrización de heridas |
| [34181622](https://pubmed.ncbi.nlm.nih.gov/34181622/) | 2021 | Revisión sistemática | Plast Reconstr Surg | Intervenciones nutricionales en el cuidado de heridas; poca evidencia para vitaminas y minerales |
| [40901583](https://pubmed.ncbi.nlm.nih.gov/40901583/) | 2025 | Revisión | World J Hepatol | Toxicidad de la vitamina A y patología hepática |
| [29173522](https://pubmed.ncbi.nlm.nih.gov/29173522/) | 2017 | Revisión | Gastroenterol Clin North Am | Vitaminas y minerales en enfermedad inflamatoria intestinal; la vitamina A dio resultados decepcionantes |
| [24419474](https://pubmed.ncbi.nlm.nih.gov/24419474/) | 2014 | Revisión | Hautarzt | Retinoides en dermatofarmacología y regulación de la proliferación celular |
| [39233460](https://pubmed.ncbi.nlm.nih.gov/39233460/) | 2024 | Revisión | Skin Res Technol | Cosmecéuticos en fotoenvejecimiento |

<!-- review:begin co-lt-20261225-vitamin_a-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Vitamin A como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01917032](https://clinicaltrials.gov/study/NCT01917032) | Effect of Home-fortification With Sprinkles in Hematologic and Nutritional Status in Preschool Children in Medellín | Phase 3 | Unknown | 100 | Fundación de Atención a la Niñez (FAN) | 2013-09 – 2013-12 |
| [NCT07860060](https://clinicaltrials.gov/study/NCT07860060) | Effect of Consuming Vitamin A-fortified Sugar on Serum Retinol Levels in Children | N/A | Completed | 76 | Banco de Alimentos de Cali | 2025-07-25 – 2025-12-16 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-vitamin_a-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19900780 | VITALIPID® - NINFANT | EMULSION INYECTABLE | COMBINACIONES | Vigente |
| 19900781 | VITALIPID® N - ADULT | EMULSION INYECTABLE | COMBINACIONES | Vigente |
| 19904368 | RETIBLAN 50 CAPSULAS | CAPSULA BLANDA | RETINOL ( VIT A) | Vigente |
| 19908281 | SUPRAVITAL | CAPSULA BLANDA | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | Vigente |
| 19939451 | MULTI-12/K1 PEDIATRICO | SOLUCION INYECTABLE | COMBINACIONES | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-vitamin_a-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Vitamin A los datos contienen 20 registro(s): 16 vigente(s) y 2 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA BLANDA | 9 |
| Forma farmacéutica | EMULSION INYECTABLE | 2 |
| Forma farmacéutica | CÁPSULA BLANDA DE GELATINA CON CUBIERTA ENTÉRICA | 2 |
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | PROCAPS S.A. | 5 |
| Titular del registro | COLMED LTDA | 3 |
| Titular del registro | FRESENIUS KABI AB | 2 |
| Titular del registro | SANDOZ CANADA INC. | 1 |
| Titular del registro | BAYER A.G. | 1 |
| Titular del registro | C.I FARMACAPSULAS S.A.S. | 1 |
| Titular del registro | otros 3 valor(es) | 3 |
| Descripción ATC | RETINOL ( VIT A) | 4 |
| Descripción ATC | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | 4 |
| Descripción ATC | COMBINACIONES | 3 |
| Descripción ATC | MULTIVITAMINAS MAS HIERRO | 3 |
| Descripción ATC | otros 2 valor(es) | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 16 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-vitamin_a-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento del modelo** (relaciones fármaco-enfermedad, no texto de prospecto): enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, úlcera péptica, sarcoidosis, hipercalcemia, nefrocalcinosis, nefrolitiasis, hiperoxaluria primaria, anemia falciforme, anemia hemolítica, hemocromatosis hereditaria, hemosiderosis, enfermedad de Wilson, enfermedad inflamatoria intestinal, colitis ulcerosa, gastroenteritis, hipervitaminosis y arteriosclerosis obliterante, entre otras.
- **Interacciones farmacológicas** (68 registradas): las de nivel **mayor** incluyen retinoides (isotretinoína, acitretina, tretinoína) y tetraciclinas (doxiciclina, tetraciclina, minociclina, omadaciclina, demeclociclina, eravaciclina, oxitetraciclina, sarecyclina). De nivel **moderado**: bexaroteno, colestiramina, colesevelam, colestipol, sevelámero y selpercatinib. De nivel **menor**: orlistat.
- **Señales de la literatura**: la vitamina A en exceso es teratogénica y se asocia con toxicidad hepática y mayor riesgo de fracturas óseas, lo que es especialmente relevante en candidatas del desarrollo (malformaciones) y en el embarazo.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación con mayor puntaje del modelo (deficiencia congénita de protrombina) carece de evidencia y de plausibilidad biológica. La candidata con más respaldo (enfermedad perinatal, en la práctica displasia broncopulmonar en prematuros) tiene revisiones Cochrane, pero el beneficio es modesto, la etiqueta es muy amplia y faltan datos de seguridad de prospecto.

<!-- review:begin co-lic-20261105-vitamin_a-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "La candidata con más respaldo (enfermedad perinatal, en la práctica displasia broncopulmonar en prematuros) tiene revisiones Cochrane, pero el beneficio es modesto, la etiqueta es muy amplia, el único registro sanitario en Colombia está cancelado y faltan datos de seguridad de prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vitamin_a-1 -->

**Para avanzar se necesita:**
- Obtener las advertencias y contraindicaciones del prospecto en INVIMA (brecha bloqueante para el tamizaje de seguridad).
- Obtener datos del mecanismo de acción desde DrugBank.
- Verificar los ensayos clínicos aleatorizados primarios detrás de las revisiones Cochrane, porque el nivel L1 de enfermedad perinatal se basa en esas revisiones y no en ensayos incluidos en los datos.
- Delimitar la indicación perinatal a una condición concreta (por ejemplo, displasia broncopulmonar en prematuros de muy bajo peso) y evaluar la vía de administración (intramuscular) y su viabilidad.
- Evaluar la situación regulatoria y el perfil de seguridad en poblaciones vulnerables (embarazo, enfermedad hepática y renal).

<!-- review:begin co-lic-20261105-vitamin_a-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Evaluar la situación regulatoria, dado que no hay registros vigentes en Colombia, y el perfil de seguridad en poblaciones vulnerables (embarazo, enfermedad hepática y renal)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vitamin_a-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-25 | «La candidata con más respaldo (enfermedad perinatal, en la p…» → «La candidata con más respaldo (enfermedad perinatal, en la p…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | «Evaluar la situación regulatoria, dado que no hay registros …» → «Evaluar la situación regulatoria y el perfil de seguridad en…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | formas de vitamina A: no solo cápsulas | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 16 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

