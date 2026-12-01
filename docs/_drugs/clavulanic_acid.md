---
layout: default
title: Clavulanic Acid
parent: Solo Predicción del Modelo (L5)
nav_order: 163
evidence_level: L5
indication_count: 10
monitor_inn: "clavulanic acid"
predicted_indications: ["Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "urogenital tuberculosis", "celiac trunk compression syndrome", "abdominal ectopic pregnancy", "abdominal cystic lymphangioma", "lymph node palisaded myofibroblastoma", "disease of uterine broad ligament"]
last_modified_at: 2026-11-25
description: "Clavulanic Acid: nueva indicación predicha, Uretritis por Ureaplasma (Ureaplasma urethritis) (nivel de evidencia L5). Indicación original: AMOXICILINA Y BETA-LACTAMASA INHIBIDOR"
---

# Clavulanic Acid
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

## Ácido clavulánico: inhibidor de betalactamasas → Uretritis por Ureaplasma (Ureaplasma urethritis)
{: .text-alpha }

## Resumen en Una Frase

El ácido clavulánico es un inhibidor de betalactamasas que se utiliza junto con la amoxicilina. El modelo TxGNN predice que podría ser efectivo para **Uretritis por Ureaplasma (Ureaplasma urethritis)**, pero actualmente no hay ensayos clínicos registrados y la literatura recuperada trata la uretritis en general, sin respaldar eficacia frente a *Ureaplasma*.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | AMOXICILINA Y BETA-LACTAMASA INHIBIDOR |
| Nueva Indicación Predicha | Uretritis por Ureaplasma (Ureaplasma urethritis) |
| Puntaje de Predicción TxGNN | 0,9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 11 de 13) |
| Número de Registros Sanitarios | 13 (vigentes: 11) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Clavulanic Acid es (traducción no oficial): «Inhibidor de la betalactamasa TEM bacteriana». Texto original en inglés: "Bacterial beta-lactamase TEM inhibitor" ([ChEMBL CHEMBL1003 (clavulanate potassium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1003), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, el ácido clavulánico inhibe las betalactamasas bacterianas y restablece la actividad de la amoxicilina frente a bacterias productoras de estas enzimas.

Sin embargo, el mecanismo no respalda bien esta predicción. *Ureaplasma* carece de pared celular, por lo que las combinaciones de betalactámico con inhibidor de betalactamasas no se esperan eficaces. El puntaje alto probablemente refleja asociaciones generales con uretritis e infecciones bacterianas genitourinarias, y no una actividad específica contra este microorganismo.

Por ello, la predicción debe considerarse con cautela: no hay un vínculo mecanístico sólido entre el fármaco y la nueva indicación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna de las publicaciones recuperadas estudia directamente el tratamiento de la uretritis por *Ureaplasma* con ácido clavulánico.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [19544099](https://pubmed.ncbi.nlm.nih.gov/19544099/) | 2009 | Revisión | Revista Española de Quimioterapia | Prevalencia y tendencia de los microorganismos que causan uretritis en hombres en el centro de Madrid |
| [21947096](https://pubmed.ncbi.nlm.nih.gov/21947096/) | 2011 | Revisión | Revista Española de Quimioterapia | Mejor tratamiento empírico de la uretritis en pacientes del centro de Madrid |
| [9669200](https://pubmed.ncbi.nlm.nih.gov/9669200/) | 1998 | Revisión | International Journal of Andrology | Posible papel de las bacterias anaerobias en la prostatitis crónica |
| [34366085](https://pubmed.ncbi.nlm.nih.gov/34366085/) | 2021 | Reporte de caso | Infectious Diseases Now | Primera asociación de *Pasteurella bettyae* con uretritis y balanitis en hombres que tienen sexo con hombres |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20004922 | KOACT 312.5 POLVO PARA RECONSTITUIR A SUSPENSIÓN ORAL | POLVO PARA RECONSTITUIR A SUSPENSION ORAL | AMOXICILINA Y BETA-LACTAMASA INHIBIDOR | Vigente |
| 20109747 | AMOXICLIN ® DUO | TABLETA RECUBIERTA | AMOXICILINA Y BETA-LACTAMASA INHIBIDOR | Vigente |
| 20121023 | AMOXCLAVER® 625 | TABLETA RECUBIERTA | AMOXICILINA Y BETA-LACTAMASA INHIBIDOR | Vigente |
| 20122253 | AMOXCLAVER® 1000 | TABLETA RECUBIERTA | AMOXICILINA Y BETA-LACTAMASA INHIBIDOR | Vigente |
| 20143321 | AMOXIDAL PLUS COMPRIMIDOS RECUBIERTOS | TABLETA RECUBIERTA | AMOXICILINA Y BETA-LACTAMASA INHIBIDOR | Vigente |

Se muestran 5 de 13 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-clavulanic_acid-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Los datos de registros son parciales, por lo que la lista puede estar incompleta." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-clavulanic_acid-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 16 interacciones. Las de nivel mayor son con **leflunomida** y **teriflunomida**. Las de nivel moderado incluyen naltrexona, balsalazida, asparaginasa, brentuximab vedotin, clofarabina, epirrubicina, idelalisib, interferón beta-1a e interferón beta-1b, pegaspargasa, peginterferón beta-1a, tioguanina, trabectedina y metotrexato.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen directamente el ácido clavulánico en la uretritis por *Ureaplasma*, y el mecanismo no es plausible porque este microorganismo no tiene pared celular. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Estudios microbiológicos o clínicos que evalúen directamente la actividad frente a *Ureaplasma*
- Datos de mecanismo de acción que justifiquen la hipótesis
- Revisión del prospecto para advertencias y contraindicaciones
- Verificación completa de los registros sanitarios vigentes en Colombia

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Los datos de registros son parciales, por lo que la lista puede estar incompleta." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1003 (clavulanate potassium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1003) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

