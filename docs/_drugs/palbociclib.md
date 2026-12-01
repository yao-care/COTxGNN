---
layout: default
title: Palbociclib
parent: Solo Predicción del Modelo (L5)
nav_order: 493
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-25
monitor_inn: "PALBOCICLIB"
predicted_indications: ["hyperthyroidism", "rheumatoid arthritis", "thrombotic disease", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta"]
description: "Palbociclib: nueva indicación predicha, Hyperthyroidism (nivel de evidencia L5). Indicación original: PALBOCICLIB"
---

# Palbociclib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Palbociclib: Hyperthyroidism
{: .text-alpha }

## Resumen en Una Frase

Palbociclib es un inhibidor de CDK4/6 registrado en Colombia, aunque el texto de indicación del registro sanitario solo repite el nombre del fármaco y no detalla la enfermedad aprobada.
El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide** (segunda predicción de mayor puntaje; la primera, hipertiroidismo, carece de cualquier respaldo), con **0 ensayos clínicos** y **4 publicaciones** (un reporte de caso, un estudio de cohorte y dos estudios preclínicos) que ofrecen un respaldo solo indirecto.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PALBOCICLIB |
| Nueva Indicación Predicha | Hyperthyroidism |
| Puntaje de Predicción TxGNN | 0.9944 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 10 de 10) |
| Número de Registros Sanitarios | 10 (vigentes: 10) |
| Decisión Recomendada | Hold |

**Nota sobre la selección:** la primera predicción de TxGNN es hipertiroidismo (0.9944), pero no tiene ensayos ni literatura (nivel L5). Este informe se centra en la artritis reumatoide, que es la predicción con evidencia más relevante. Las demás predicciones se comentan al final.

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Palbociclib (traducción no oficial): «El palbociclib es un inhibidor de las cinasas dependientes de ciclinas (CDK) 4 y 6. La ciclina D1 y las CDK4/6 se encuentran corriente abajo de vías de señalización que conducen a la proliferación celular. In vitro, el palbociclib redujo la proliferación celular de líneas celulares de cáncer de mama positivas para el receptor de estrógeno (RE) al bloquear la progresión de la célula de la fase G1 a la fase S del ciclo celular.» Texto original en inglés: "Palbociclib is an inhibitor of cyclin-dependent kinases (CDK) 4 and 6. Cyclin D1 and CDK4/6 are downstream of signaling pathways which lead to cellular proliferation. In vitro, palbociclib reduced cellular proliferation of estrogen receptor (ER)-positive breast cancer cell lines by blocking progression of the cell from G1 into S phase of the cell cycle." ([DailyMed: Ibrance (palbociclib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89a142d5-7e61-48bf-9e77-e2cd124c4792), versión del 2026-07-06; consultado el 2026-11-19). Según la información conocida, palbociclib es un inhibidor de las quinasas dependientes de ciclina 4 y 6 (CDK4/6), utilizado en cáncer de mama con receptores hormonales positivos y HER2 negativo. Su eficacia en esa indicación está bien establecida en la literatura, aunque el registro colombiano no la detalla.

La relación con la artritis reumatoide es plausible desde lo biológico: la inhibición de CDK4/6 frena la proliferación celular, y en la artritis reumatoide los fibroblastos sinoviales proliferan en exceso y contribuyen al daño articular. Un estudio preclínico (PMID 39940918) señala que la hiperplasia sinovial en ratones con artritis depende de CDK6 y no de CDK4, y otro (PMID 25165034) indica que regular el ciclo celular junto con el bloqueo de citocinas potencia el efecto antiartrítico sin aumentar la inmunosupresión.

Un reporte de caso (PMID 33587021) describe mejoría de la artritis reumatoide en una paciente con cáncer de mama tratada con palbociclib. Sin embargo, la evidencia es indirecta y no existen ensayos clínicos registrados. El mismo grupo de estudios preclínicos menciona mielosupresión como posible limitación.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40504547](https://pubmed.ncbi.nlm.nih.gov/40504547/) | 2025 | Cohorte | The Oncologist | Analiza enfermedades autoinmunes preexistentes y emergentes en pacientes con cáncer de mama que reciben inhibidores de CDK4/6 y terapia endocrina; los resultados específicos para artritis reumatoide no pueden confirmarse con la información disponible |
| [33587021](https://pubmed.ncbi.nlm.nih.gov/33587021/) | 2021 | Reporte de caso | Modern Rheumatology Case Reports | Mujer de 56 años con artritis reumatoide y cáncer de mama que mejoró su artritis durante el tratamiento con palbociclib |
| [25165034](https://pubmed.ncbi.nlm.nih.gov/25165034/) | 2016 | Preclínico (modelo animal) | Annals of the Rheumatic Diseases | Inhibir el ciclo celular de fibroblastos sinoviales con inhibidores de CDK mejoró la enfermedad en modelos animales sin debilitar la inmunidad adquirida; el efecto aumenta al combinarse con bloqueo de citocinas |
| [39940918](https://pubmed.ncbi.nlm.nih.gov/39940918/) | 2025 | Preclínico (animal/celular) | International Journal of Molecular Sciences | La hiperplasia sinovial en ratones artríticos depende de CDK6 y no de CDK4; palbociclib se ha explorado como opción para artritis reumatoide, con mielosupresión en estudios preclínicos |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20145979 | REAMPLA® | CAPSULA DURA | PALBOCICLIB | Vigente |
| 20195984 | REAMPLA® 125 MG TABLETAS RECUBIERTAS | TABLETA CUBIERTA CON PELICULA | PALBOCICLIB | Vigente |
| 20195993 | REAMPLA® 100 MG TABLETAS RECUBIERTAS | TABLETA CUBIERTA CON PELICULA | PALBOCICLIB | Vigente |
| 20196171 | REAMPLA® 75 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | PALBOCICLIB | Vigente |
| 20196854 | PABPCIB® 75 MG CAPSULAS | CAPSULA DURA | PALBOCICLIB | Vigente |

Se muestran 5 de 10 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de CDK4/6) |
| Riesgo de Mielosupresión | Alto según la literatura general de la clase (la neutropenia es un efecto frecuente); un estudio preclínico (PMID 39940918) también refiere mielosupresión inducida por palbociclib |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** se identificaron 100 interacciones en total; entre las principales (muestra de 20 revisadas):
  - **Mayores:** claritromicina, cobicistat, deferiprona y lexidronam de samario (153Sm).
  - **Moderadas (algunas relevantes):** aprepitant, dexametasona, cimetidina, miconazol, clotrimazol, simvastatina, cisaprida, cilostazol y deferasirox.
  - **Menor:** prucaloprida.
- **Señal de tromboembolismo:** estudios de farmacovigilancia (PMIDs 36794339, 39083396, 39123221) asocian los inhibidores de CDK4/6 con eventos tromboembólicos, algo a considerar en cualquier población nueva.
- **Toxicidad pulmonar:** la literatura describe enfermedad pulmonar intersticial con esta clase (PMID 37994878).

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia para artritis reumatoide se limita a estudios preclínicos, un reporte de caso y un estudio de cohorte sin confirmación de resultados, sin ensayos clínicos registrados (nivel L4). Además, el medicamento está comercializado en Colombia con 10 registros sanitarios vigentes, y la mielosupresión y la señal tromboembólica exigen cautela en una enfermedad crónica no oncológica.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), actualmente no disponible.
- Completar los datos del mecanismo de acción desde DrugBank.
- Confirmar la indicación aprobada original, ya que el registro solo repite el nombre del fármaco.
- Revisar el texto completo del estudio de cohorte (PMID 40504547) para valorar el efecto sobre la artritis reumatoide.
- Evaluar en estudios preclínicos y de fase temprana la seguridad (mielosupresión, tromboembolismo) y la dosis en artritis reumatoide.
- Aclarar la situación comercial en Colombia.

<!-- review:begin co-lic-20261105-palbociclib-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación comercial en Colombia, dado que no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-palbociclib-1 -->

**Otras predicciones del modelo (no recomendadas por ahora):**
- **Hipertiroidismo (0.9944) y resistencia a la hormona tiroidea por mutación del receptor beta (0.9930):** sin ensayos ni literatura (L5); no hay vínculo biológico evidente con la inhibición de CDK4/6 y la predicción parece basada en asociaciones de red. Decisión: Hold.
- **Enfermedad trombótica (0.9932):** la literatura describe la trombosis como un evento adverso de los inhibidores de CDK4/6, no como un beneficio terapéutico. Esta dirección carece de respaldo y podría ser perjudicial. Decisión: Hold.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 4 → 8 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ibrance (palbociclib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89a142d5-7e61-48bf-9e77-e2cd124c4792) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

