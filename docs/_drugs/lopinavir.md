---
layout: default
title: Lopinavir
parent: Evidencia Moderada (L3-L4)
nav_order: 409
evidence_level: L4
indication_count: 3
last_modified_at: 2026-11-25
description: "Lopinavir: nueva indicación predicha, Infección por el virus de la inmunodeficiencia simia (SIV) (nivel de evidencia L4). Indicación original: Lopinavir y ritonavir"
monitor_inn: "LOPINAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Lopinavir
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **3** 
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

## Lopinavir: De Lopinavir y Ritonavir (infección por VIH) a Infección por el Virus de la Inmunodeficiencia Simia
{: .text-alpha }

## Resumen en Una Frase

Lopinavir es un inhibidor de la proteasa del VIH-1, registrado en Colombia en combinación con ritonavir. El modelo TxGNN predice que podría ser efectivo para la **infección por el virus de la inmunodeficiencia simia (SIV)**, con **0 ensayos clínicos** y **3 publicaciones** (todas en modelos animales primates) que respaldan de forma indirecta esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Lopinavir y ritonavir |
| Nueva Indicación Predicha | Infección por el virus de la inmunodeficiencia simia (SIV) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 8) |
| Número de Registros Sanitarios | 8 (vigentes: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Lopinavir es (traducción no oficial): «Inhibidor de la proteasa del virus de la inmunodeficiencia humana de tipo 1». Texto original en inglés: "Human immunodeficiency virus type 1 protease inhibitor" ([ChEMBL CHEMBL729 (lopinavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL729), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, lopinavir es un inhibidor de la proteasa del VIH-1 que se administra junto con ritonavir (que potencia sus niveles en sangre). Su eficacia frente al VIH-1 está establecida, y mecanísticamente podría ser aplicable al SIV.

El SIV es un lentivirus muy cercano al VIH, y su proteasa es estructuralmente similar. Por ello, es plausible que el mecanismo antiviral se traslade. Los tres estudios disponibles se realizaron en macacos: terapia antirretroviral cuádruple en macacos infectados con SIV, un virus quimérico SHIV con proteasa del VIH-1 en macacos rhesus, y terapia antirretroviral oral (incluido lopinavir/ritonavir) en monos infectados con SHIV.

Conviene tener presente que el SIV es una enfermedad de modelo animal/veterinaria, por lo que no existe una ruta de desarrollo clínico en humanos. Su valor principal es como modelo traslacional para el VIH, indicación para la cual lopinavir/ritonavir ya está aprobado. Las otras dos predicciones (síndrome de inmunodeficiencia adquirida felino y un trastorno del neurodesarrollo raro) tienen puntajes casi idénticos, que provienen del modelo TxGNN (aprendizaje profundo) y pueden reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, sobre todo en el segundo caso, donde no se identificó un vínculo mecanístico claro.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Estudio animal | Journal of Virology | Decaimiento viral rápido en macacos cynomolgus infectados con SIVmac251 que recibieron terapia antirretroviral cuádruple durante 7 días |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | Estudio animal | Microbes and Infection | Construcción de un SHIV con gen de proteasa del VIH-1 que infecta macacos rhesus; útil para probar in vivo inhibidores de la proteasa |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Estudio animal | Journal of Virological Methods | Efecto de la terapia antirretroviral oral (AZT, 3TC y lopinavir/ritonavir) sobre el subconjunto CD8 en macacos con infección crónica por SHIV 89.6P |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20115574 | LOPINAVIR 200 MG + RITONAVIR 50 MG | TABLETA RECUBIERTA | LOPINAVIR Y RITONAVIR | Vigente |
| 20215036 | LOPARTA® 40MG/10MG | GRANULOS | LOPINAVIR Y RITONAVIR | Vigente |
| 20164472 | LOPARTA | TABLETA RECUBIERTA | LOPINAVIR Y RITONAVIR | Vigente |
| 20087233 | LOPIMUNE® | TABLETA RECUBIERTA | LAPINOVIR Y RITONAVIR | Temp. no comerc - Vigente |
| 20094237 | RITOPIN® 100 MG + 25 MG TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LAPINOVIR Y RITONAVIR | Temp. no comerc - Vigente |

Se muestran 5 de 8 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Consideraciones de Seguridad

No hay advertencias ni contraindicaciones de prospecto en los datos compilados. Se recomienda consultar el prospecto para esa información.

- **Contraindicaciones o condiciones de precaución según el grafo de conocimiento** (relaciones fármaco-enfermedad del grafo, no texto del prospecto): síndrome de QT largo (incluido el familiar), torsades de pointes, paro cardíaco súbito, enfermedad de conducción cardíaca, bloqueo auriculoventricular, cardiomiopatías, isquemia miocárdica y enfermedad coronaria; pancreatitis; enfermedad hepática, cirrosis, infección crónica por hepatitis B o C; enfermedad de la vesícula biliar; hiperglucemia, diabetes mellitus y cetoacidosis diabética; hipertrigliceridemia e hiperlipidemia familiar combinada; hiperbilirrubinemia y síndrome de Gilbert; deficiencia de potasio; hemofilia.
- **Interacciones farmacológicas**: se identificaron 65 interacciones; entre las principales de gravedad **mayor** están:
  - Dolasetrón
  - Papaverina

  Entre las de gravedad **moderada** se encuentran acarbosa, dapagliflozina, metformina, famotidina, levofloxacino, ondansetrón, palonosetrón y varios laxantes (bisacodilo, lactulosa, lactitol, hidróxido y citrato de magnesio, glicerina, aceite mineral, aceite de ricino, fenolftaleína). Cimetidina y clotrimazol se clasifican como **menores**.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia se limita a tres estudios preclínicos en primates no humanos, sin ensayos clínicos. Además, el SIV es una enfermedad de modelo animal sin ruta de desarrollo clínico en humanos.

<!-- review:begin co-lic-20261105-lopinavir-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el SIV es una enfermedad de modelo animal sin ruta de desarrollo clínico en humanos, y el fármaco no tiene registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-lopinavir-1 -->

**Para avanzar se necesita:**
- Definir si existe un objetivo de reposicionamiento relevante en humanos; el valor del SIV es como modelo traslacional del VIH, indicación ya aprobada.
- Datos detallados del mecanismo de acción.
- Advertencias y contraindicaciones del prospecto de INVIMA (actualmente un vacío bloqueante para el tamizaje de seguridad).
- Revisar si las predicciones con puntajes casi idénticos (síndrome de inmunodeficiencia adquirida felino y trastorno del neurodesarrollo) son artefactos del modelo; la segunda carece de vínculo mecanístico identificable.

<!-- review:begin co-lic-20261105-lopinavir-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Revisar si las predicciones con puntajes casi idénticos (síndrome de inmunodeficiencia adquirida felino y trastorno del neurodesarrollo) son artefactos del modelo; la segunda carece de vínculo mecanístico identificable. / Aclarar la situación regulatoria: ambos registros están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-lopinavir-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y el fármaco no tiene registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la situación regulatoria: ambos registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL729 (lopinavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL729) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

