---
layout: default
title: Clofazimina
parent: Solo Predicción del Modelo (L5)
nav_order: 208
evidence_level: L5
indication_count: 3
drugbank_id: DB00845
monitor_inn: "Clofazimine"
predicted_indications: ["pneumocystosis", "malaria", "gastrin secretion abnormality"]
last_modified_at: 2026-12-22
description: "Clofazimina: nueva indicación predicha, Neumocistosis (pneumocystosis) (nivel de evidencia L5). Indicación original: CLOFAZIMINA"
---

# Clofazimina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Clofazimina: Neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Clofazimina es un fármaco antimicobacteriano lipofílico que se usa en esquemas contra micobacterias (lepra y tuberculosis resistente).
El modelo TxGNN predice que podría ser efectivo para **Neumocistosis (pneumocystosis)**,
pero actualmente **no hay ensayos clínicos** y la literatura disponible es **indirecta** (4 publicaciones que no demuestran eficacia contra *Pneumocystis*).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CLOFAZIMINA |
| Nueva Indicación Predicha | Neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clofazimina (traducción no oficial): «LAMPRENE es un fármaco antimicobacteriano. […] Clofazimina ejerce un efecto bactericida lento sobre Mycobacterium leprae (bacilo de Hansen). Clofazimina inhibe el crecimiento de las micobacterias y se une preferentemente al ADN micobacteriano. Clofazimina también ejerce propiedades antiinflamatorias en el tratamiento de las reacciones de eritema nudoso leproso.» Texto original en inglés: "LAMPRENE is an anti-mycobacterial drug. […] Clofazimine exerts a slow bactericidal effect on Mycobacterium leprae (Hansen’s bacillus). Clofazimine inhibits mycobacterial growth and binds preferentially to mycobacterial DNA. Clofazimine also exerts anti-inflammatory properties in treating erythema nodosum leprosum reactions." ([DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250), versión del 2026-08-17; consultado el 2026-12-21). Según la información conocida, clofazimina es un fármaco lipofílico usado contra micobacterias, y mecanísticamente podría ser aplicable a la neumocistosis, aunque este vínculo no está demostrado.

La literatura disponible es indirecta. Un estudio de 1990 examinó cómo fármacos antimicobacterianos y antineumocystis interactúan con membranas de fosfolípidos, lo que sugiere un posible mecanismo relacionado con membranas, pero no constituye evidencia clínica de eficacia. Los demás trabajos describen clofazimina como profilaxis de infección por *Mycobacterium avium* en pacientes con SIDA, o casos de coinfección de *Pneumocystis* con micobacterias, donde clofazimina se usaba contra las micobacterias y no contra *Pneumocystis*.

Ningún estudio citado evalúa directamente clofazimina como tratamiento de la neumonía por *Pneumocystis*. Por ello, el puntaje del modelo (0,9990) debe entenderse solo como una predicción computacional y el nivel de evidencia se limita a L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8501340](https://pubmed.ncbi.nlm.nih.gov/8501340/) | 1993 | Ensayo clínico aleatorizado abierto | The Journal of Infectious Diseases | Clofazimina como profilaxis de la infección diseminada por *M. avium* en 110 pacientes con VIH; no evalúa *Pneumocystis* como objetivo de tratamiento |
| [2160335](https://pubmed.ncbi.nlm.nih.gov/2160335/) | 1990 | In vitro / mecanístico | Chemistry and Physics of Lipids | Efecto de clofazimina y otros fármacos lipofílicos sobre el comportamiento termotrópico de liposomas |
| [2714863](https://pubmed.ncbi.nlm.nih.gov/2714863/) | 1989 | Reporte de caso | Infection | Paciente con SIDA con enfermedad pulmonar por *M. kansasii* complicada con neumonía por *P. carinii*; clofazimina formaba parte del tratamiento antimicobacteriano |
| [11363899](https://pubmed.ncbi.nlm.nih.gov/11363899/) | 1996 | Revisión | PI Perspective | Actualización general sobre infecciones oportunistas |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20274960 | CLOFZIMIN® 100 MG | TABLETA RECUBIERTA | CLOFAZIMINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

## Citotoxicidad

No aplica a esta indicación: clofazimina no se clasifica como antineoplásico.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es muy alto, pero no existe ningún ensayo clínico ni estudio que demuestre eficacia de clofazimina contra *Pneumocystis*. La evidencia disponible es indirecta y corresponde al nivel L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de INVIMA para completar el análisis de seguridad
- Estudios *in vitro* y en modelos animales de actividad anti-*Pneumocystis*
- Comparación con los tratamientos estándar de la neumocistosis antes de plantear estudios clínicos

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

