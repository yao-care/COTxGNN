---
layout: default
title: Clofazimine
parent: Solo Predicción del Modelo (L5)
nav_order: 169
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Clofazimine: nueva indicación predicha, Neumocistosis (nivel de evidencia L5). Indicación original: CLOFAZIMINA"
monitor_inn: "Clofazimine"
predicted_indications: ["pneumocystosis", "malaria", "gastrin secretion abnormality"]
---

# Clofazimine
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

## Clofazimina: De Indicación Original (Clofazimina) a Neumocistosis
{: .text-alpha }

## Resumen en Una Frase

Clofazimina es un fármaco antimicobacteriano (de la clase de las riminofenazinas) que en Colombia se registró bajo la denominación "CLOFAZIMINA"; en la literatura se utiliza dentro de esquemas combinados para la lepra y la tuberculosis resistente.
El modelo TxGNN predice que podría ser efectivo para **neumocistosis**, pero **no hay ensayos clínicos** y la literatura recuperada no evalúa el fármaco contra *Pneumocystis*.
La predicción se apoya únicamente en el puntaje del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CLOFAZIMINA (el registro sanitario no detalla una indicación en texto) |
| Nueva Indicación Predicha | Neumocistosis |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clofazimine (traducción no oficial): «LAMPRENE es un fármaco antimicobacteriano. […] Clofazimina ejerce un efecto bactericida lento sobre Mycobacterium leprae (bacilo de Hansen). Clofazimina inhibe el crecimiento de las micobacterias y se une preferentemente al ADN micobacteriano. Clofazimina también ejerce propiedades antiinflamatorias en el tratamiento de las reacciones de eritema nudoso leproso.» Texto original en inglés: "LAMPRENE is an anti-mycobacterial drug. […] Clofazimine exerts a slow bactericidal effect on Mycobacterium leprae (Hansen’s bacillus). Clofazimine inhibits mycobacterial growth and binds preferentially to mycobacterial DNA. Clofazimine also exerts anti-inflammatory properties in treating erythema nodosum leprosum reactions." ([DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250), versión del 2026-08-17; consultado el 2026-11-19). Según la información conocida, la clofazimina es una riminofenazina antimicobacteriana, con actividad de alteración de membranas y ciclo redox, y se emplea junto con otros antibacterianos en la terapia multifármaco de la lepra y en esquemas para tuberculosis resistente.

La relación con la nueva indicación es débil. *Pneumocystis* es un hongo, y no se reconoce actividad de la clofazimina contra este organismo. No se identificó un vínculo mecanístico directo. El puntaje del modelo es alto (0.999), pero no está respaldado por datos clínicos ni preclínicos.

La literatura recuperada menciona la neumocistosis solo como infección oportunista concurrente en pacientes con sida (por ejemplo, un ensayo de profilaxis contra el complejo *Mycobacterium avium* y un reporte de caso de coinfección). En ninguno de ellos la neumocistosis es el objetivo del tratamiento con clofazimina. Por ello, la predicción debe considerarse especulativa.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8501340](https://pubmed.ncbi.nlm.nih.gov/8501340/) | 1993 | Ensayo clínico aleatorizado, abierto | The Journal of Infectious Diseases | 110 pacientes con VIH evaluaron clofazimina (50 mg) como profilaxis de infección diseminada por el complejo *M. avium*. No trata *Pneumocystis*; la neumocistosis previa fue solo criterio de inclusión. |
| [2714863](https://pubmed.ncbi.nlm.nih.gov/2714863/) | 1989 | Reporte de caso | Infection | Paciente con sida con enfermedad pulmonar por *M. kansasii* y neumonía por *P. carinii*; recuperó con isoniazida, etambutol, clofazimina, ciprofloxacino y, tras la neumonía, trimetoprima-sulfametoxazol. La mejoría de la neumocistosis se atribuye al antimicrobiano específico, no a la clofazimina. |
| [11363899](https://pubmed.ncbi.nlm.nih.gov/11363899/) | 1996 | Revisión | PI Perspective | Actualización general sobre infecciones oportunistas; sin resumen disponible ni datos específicos de clofazimina en neumocistosis. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20274960 | CLOFZIMIN® 100 MG | TABLETA RECUBIERTA | CLOFAZIMINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

No corresponde: la clofazimina es un antimicobacteriano, no un fármaco antineoplásico, por lo que esta sección no aplica.

---

<!-- review:begin co-lf-20261225-clofazimine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Clofazimine los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | VESALIUS PHARMA S.A.S. | 1 |
| Descripción ATC | CLOFAZIMINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-clofazimine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones o precauciones según el grafo de conocimiento del modelo (no provienen del prospecto):** enfermedad hepática, enfermedad de la vesícula biliar, enfermedades diarreicas, úlcera péptica activa, enfermedades del sistema digestivo e intestinales, infarto esplénico, enfermedad del bazo e hiperesplenismo.
- **Interacciones y farmacología:** solo se identificó una asociación de tipo farmacológico con la proteína ZC3H14 (dedo de zinc tipo CCCH 14); no corresponde a una interacción con otro medicamento y no tiene nivel de gravedad asignado. Se reportó además actividad antiviral *in vitro* contra SARS-CoV-2 (CE50 0.31 µM) y MERS-CoV (CE50 1.48 µM), sin relevancia directa para esta predicción.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es alto, pero no hay ensayos clínicos, ni estudios preclínicos, ni vínculo mecanístico plausible con *Pneumocystis*; la literatura solo menciona la neumocistosis como infección concurrente.

<!-- review:begin co-lic-20261105-clofazimine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El puntaje del modelo es alto, pero no hay ensayos clínicos, ni estudios preclínicos, ni vínculo mecanístico plausible con *Pneumocystis*; la literatura solo menciona la neumocistosis como infección concurrente. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-clofazimine-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y evidencia *in vitro* o en modelos animales de actividad contra *Pneumocystis*.
- Obtener y revisar el prospecto de INVIMA para advertencias y contraindicaciones oficiales.
- Valorar otras predicciones del modelo con más soporte: la malaria presenta evidencia indirecta (un estudio *in vitro* con análogos de clofazimina, nivel L4), aunque también carece de datos clínicos.

<!-- review:begin co-lic-20261031-clofazimine-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar la situación regulatoria en Colombia (registro cancelado) y la disponibilidad del fármaco. / Valorar otras predicciones del modelo con más soporte: la malaria presenta evidencia indirecta (un estudio *in vitro* con análogos de clofazimina, nivel L4), aunque también carece de datos clínicos." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-clofazimine-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria en Colombia (registro cancelado) y la disponibilidad del fármaco" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

