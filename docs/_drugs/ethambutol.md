---
layout: default
title: Ethambutol
parent: Solo Predicción del Modelo (L5)
nav_order: 266
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-25
description: "Ethambutol: nueva indicación predicha, Epiglotitis (nivel de evidencia L5). Indicación original: ETMABUTOL"
monitor_inn: "ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
---

# Ethambutol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Etambutol: De Tuberculosis (indicación registrada como "Etambutol") a Epiglotitis
{: .text-alpha }

## Resumen en Una Frase

Etambutol es un antimicobacteriano usado originalmente como parte de los esquemas de tratamiento de la tuberculosis; el registro sanitario local solo consigna "ETMABUTOL" como indicación.
El modelo TxGNN predice que podría ser efectivo para **epiglotitis**, pero no hay ensayos clínicos y solo existe **1 publicación** (una serie de casos de tuberculosis laríngea) que se relaciona con esta dirección, por lo que la evidencia es muy débil.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ETMABUTOL (texto del registro INVIMA; corresponde al uso antituberculoso) |
| Nueva Indicación Predicha | Epiglotitis |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Autorizado pero no comercializado (registros: 2) |
| Número de Registros Sanitarios | 2 (vigentes: 0) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Ethambutol es (traducción no oficial): «Inhibidor de la arabinosiltransferasa A». Texto original en inglés: "Arabinosyltransferase A inhibitor" ([ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, el etambutol inhibe la arabinosil transferasa de las micobacterias e interfiere con la síntesis de la pared celular de *Mycobacterium tuberculosis*. Su eficacia en tuberculosis está comprobada, siempre dentro de esquemas combinados.

La única evidencia vinculada a epiglotitis es una serie de 41 casos de tuberculosis laríngea (1975-1985), en la que la epiglotis fue uno de los sitios afectados y los pacientes recibieron isoniazida, rifampicina y etambutol, entre otros. Esto respalda actividad frente a la afectación tuberculosa de la vía aérea superior, no frente a la epiglotitis en general.

La epiglotitis suele ser causada por *Haemophilus influenzae* tipo b y otras bacterias que el etambutol no cubre, ya que su actividad se limita a micobacterias. Por ello, el puntaje alto del modelo probablemente refleja la cercanía en la red de conocimiento con la tuberculosis laríngea y no una base mecanística real para la indicación predicha.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Serie de casos | The European Respiratory Journal | 41 casos de tuberculosis laríngea; la epiglotis fue el segundo sitio más afectado tras las cuerdas vocales verdaderas. El tratamiento incluyó isoniazida, rifampicina y etambutol, entre otros. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20272629 | ECOX® 400 MG TABLETAS | TABLETA RECUBIERTA | ETMABUTOL | Temp. no comerc - Vigente |
| 20003165 | FORECOX-TRAC TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | RIFAMPICINA PIRAZINAMIDA ETAMBUTOL ISONIAZIDA | Temp. no comerc - Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Enfermedades asociadas a contraindicación (según grafo de conocimiento, no texto del prospecto)**: enfermedad renal, piouréter, gota, retinopatía diabética, catarata diabética y neuritis óptica.
- **Interacciones Farmacológicas**: se identificaron 112 interacciones. Las de nivel moderado incluyen metronidazol, ácido picosulfúrico, naltrexona, rosuvastatina, simvastatina, tinidazol e hidróxido de aluminio. Otras de nivel no clasificado incluyen clotrimazol, pantoprazol, morfina, omeprazol, lansoprazol, vancomicina, prednisona, nistatina, hidrocortisona, cloruro de potasio, sulfasalazina, prednisolona y ranitidina.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos y la única publicación es una serie de casos de tuberculosis laríngea en la que el etambutol formaba parte de un esquema combinado. No hay base mecanística para tratar la epiglotitis bacteriana habitual, y el estado actual de sus registros sanitarios locales figura en el Resumen rápido y en la tabla de Información de Mercado en Colombia.

<!-- review:begin co-lic-20261125-ethambutol-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "y el producto local tiene su único registro cancelado." Corregido según los datos del INVIMA: los registros sanitarios con etambutol figuran como «Temp. no comerc - Vigente» y no hay uno solo (incluye la combinación FORECOX-TRAC). Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-12-01: se eliminaron cifras o estados fijos de los registros sanitarios; el estado actual está en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125-ethambutol-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones) para completar el análisis de seguridad
- Evidencia clínica específica que distinga la epiglotitis tuberculosa de la epiglotitis bacteriana común
- Verificar si existe algún producto con etambutol vigente en Colombia
- Considerar que otras indicaciones predichas (laringitis, peritonitis) también se limitan a formas tuberculosas, donde el etambutol ya es parte del tratamiento estándar y no constituye un reposicionamiento real

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «el producto local tiene su único registro cancelado» → «sus registros sanitarios locales figuran como temporalmente no comerci…» | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

