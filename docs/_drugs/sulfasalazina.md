---
layout: default
title: Sulfasalazina
parent: Solo Predicción del Modelo (L5)
nav_order: 775
evidence_level: L5
indication_count: 8
drugbank_id: DB00795
monitor_inn: "Sulfasalazine"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "congenital hypotrichosis with juvenile macular dystrophy", "osteoarthritis", "WHIM syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis"]
last_modified_at: 2026-12-22
description: "Sulfasalazina: nueva indicación predicha, Síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome) (nivel de evidencia L5). Indicación original: SULFASALAZINA"
---

# Sulfasalazina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Sulfasalazina: Síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome)
{: .text-alpha }

## Resumen en Una Frase

Sulfasalazina es un fármaco antiinflamatorio oral con registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; es una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | SULFASALAZINA |
| Nueva Indicación Predicha | Síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome) |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Sulfasalazina (traducción no oficial): «El modo de acción de la sulfasalazina (SSZ) o de sus metabolitos, el ácido 5-aminosalicílico (5-ASA) y la sulfapiridina (SP), puede estar relacionado con las propiedades antiinflamatorias y/o inmunomoduladoras observadas en modelos animales e in vitro, con su afinidad por el tejido conjuntivo y/o con la concentración relativamente alta que alcanza en los líquidos serosos, el hígado y las paredes intestinales, como se demostró en estudios autorradiográficos en animales. En la colitis ulcerosa, los estudios clínicos en los que se utilizó la administración rectal de SSZ, SP y 5-ASA han indicado que la acción terapéutica principal podría residir en la fracción 5-ASA.» Texto original en inglés: "The mode of action of sulfasalazine (SSZ) or its metabolites, 5-aminosalicylic acid (5-ASA) and sulfapyridine (SP), may be related to the anti-inflammatory and/or immunomodulatory properties that have been observed in animal and in vitro models, to its affinity for connective tissue, and/or to the relatively high concentration it reaches in serous fluids, the liver and intestinal walls, as demonstrated in autoradiographic studies in animals. In ulcerative colitis, clinical studies utilizing rectal administration of SSZ, SP and 5-ASA have indicated that the major therapeutic action may reside in the 5-ASA moiety." ([DailyMed: Azulfidine En-Tabs (sulfasalazine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b9ef541a-93c8-4428-ba45-398aa0b327d1), versión del 2026-10-27; consultado el 2026-12-21). Según la información conocida, la sulfasalazina presenta actividad antiinflamatoria, asociada a la inhibición de NF-kB y a la inhibición del sistema xCT (system xc-).

El síndrome de braquidactilia-sindactilia es un trastorno esquelético del desarrollo, ultra raro, relacionado con la formación de las extremidades. No se identifica un vínculo mecanístico entre las vías antiinflamatorias de la sulfasalazina y la patología del patrón de las extremidades.

El puntaje de TxGNN es alto (0,9994), pero corresponde únicamente a una predicción basada en el modelo. Sin estudios que la sustenten, no puede considerarse una hipótesis con respaldo mecanístico o clínico. La similitud con la indicación original tampoco ha sido evaluada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19947421 | SULFASALAZINA 500 MG TABLETAS | TABLETA CON CUBIERTA ENTERICA CON PELICULA | SULFASALAZINA | Vigente |
| 20026114 | SALAZIN® | TABLETA DE LIBERACION RETARDADA | SULFASALAZINA | Vigente |
| 20168960 | SULFASALAZINA 500 MG TABLETA CON CUBIERTA ENTÉRICA | TABLETA CON CUBIERTA ENTERICA(GRAGEA) | SULFASALAZINA | Vigente |
| 201145 | ROSULFANT® 500 MG | TABLETA CON RECUBRIMIENTO ENTÉRICO | SULFASALAZINA | Temp. no comerc - Vigente |
| 20077756 | SULFASALAZINA GRAGEAS | TABLETA CON CUBIERTA ENTERICA(GRAGEA) | SULFASALAZINA | Temp. no comercializado - En Trámite Renov |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo TxGNN, sin ensayos clínicos, sin literatura y sin un vínculo mecanístico plausible entre la sulfasalazina y esta enfermedad del desarrollo esquelético.

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (por ejemplo, desde DrugBank) y una hipótesis biológica que conecte el fármaco con las vías de formación de las extremidades
- Estudios preclínicos o de mecanismo que apoyen la hipótesis
- Advertencias y contraindicaciones del prospecto de INVIMA para completar la evaluación de seguridad

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Azulfidine En-Tabs (sulfasalazine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b9ef541a-93c8-4428-ba45-398aa0b327d1) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Azulfidine En-Tabs (sulfasalazine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b9ef541a-93c8-4428-ba45-398aa0b327d1) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

