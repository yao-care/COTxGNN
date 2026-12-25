---
layout: default
title: Zidovudine
parent: Solo Predicción del Modelo (L5)
nav_order: 668
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-23
description: "Zidovudine: nueva indicación predicha, Síndrome de inmunodeficiencia adquirida felina (nivel de evidencia L5). Indicación original: Zidovudina"
monitor_inn: "Zidovudine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
---

# Zidovudine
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

## Zidovudina: De Tratamiento del VIH a Síndrome de Inmunodeficiencia Adquirida Felina
{: .text-alpha }

## Resumen en Una Frase

Zidovudina es un antirretroviral (inhibidor nucleosídico de la transcriptasa inversa), con registros sanitarios en Colombia como zidovudina sola y en combinación con lamivudina.
El modelo TxGNN predice que podría ser efectivo para **síndrome de inmunodeficiencia adquirida felina (FIV)**, pero la evidencia proviene únicamente de **20 publicaciones** en animales (gatos), sin ningún ensayo clínico ni evidencia en humanos.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Zidovudina (registro INVIMA; el texto de indicación aprobado solo indica el nombre del principio activo) |
| Nueva Indicación Predicha | Síndrome de inmunodeficiencia adquirida felina |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 6) |
| Número de Registros Sanitarios | 6 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Zidovudine (traducción no oficial): «La zidovudina es un antirretroviral. […] La zidovudina es un análogo de nucleósido sintético. A nivel intracelular, la zidovudina se fosforila a su metabolito activo 5′-trifosfato, el trifosfato de zidovudina (ZDV-TP). El principal modo de acción del ZDV-TP es la inhibición de la transcriptasa inversa (RT) mediante la terminación de la cadena de ADN tras la incorporación del análogo de nucleótido.» Texto original en inglés: "Zidovudine is an antiretroviral agent. […] Zidovudine is a synthetic nucleoside analogue. Intracellularly, zidovudine is phosphorylated to its active 5′-triphosphate metabolite, zidovudine triphosphate (ZDV-TP). The principal mode of action of ZDV-TP is inhibition of reverse transcriptase (RT) via DNA chain termination after incorporation of the nucleotide analogue." ([DailyMed: Retrovir (zidovudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6df09f15-b102-431c-adde-d7aeef6f5d84), versión del 2024-11-13; consultado el 2026-11-19). Según la información conocida, la zidovudina es un análogo de la timidina que, tras fosforilarse dentro de la célula, inhibe la transcriptasa inversa viral. Su eficacia en la infección por VIH está comprobada, y mecanísticamente podría ser aplicable a otros lentivirus que dependen de la misma enzima.

El virus de la inmunodeficiencia felina (FIV) es un lentivirus que utiliza transcriptasa inversa, por lo que el mecanismo es plausible. Los estudios en gatos, incluidos un modelo de ratón SCID-felino y gatos infectados naturalmente, muestran reducciones de la carga viral plasmática y mejoras parciales en parámetros inmunológicos.

Sin embargo, es una evidencia indirecta y solo en animales. No existen ensayos en humanos y la enfermedad predicha no es una enfermedad humana, por lo que no representa una nueva indicación terapéutica para pacientes. El puntaje alto del modelo probablemente refleja la similitud entre esta enfermedad y el VIH, más que un valor clínico nuevo. Además, existe un estudio de toxicidad en gatos (PMID 2163339) que genera preocupación.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se listan 10 de las 20 publicaciones disponibles, priorizando estudios clínicos y preclínicos sobre revisiones.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [22816032](https://pubmed.ncbi.nlm.nih.gov/22816032/) | 2012 | Estudio clínico veterinario | Viruses | Compara protocolos antirretrovirales (ZDV sola, con interferón-α, con lamivudina o con ácido valproico) en gatos con FIV infectados naturalmente, con seguimiento de un año |
| [7618256](https://pubmed.ncbi.nlm.nih.gov/7618256/) | 1995 | Preclínico (ratón SCID-felino) | Vet Immunol Immunopathol | AZT redujo la carga de provirus y mejoró la función inmune humoral |
| [7688949](https://pubmed.ncbi.nlm.nih.gov/7688949/) | 1993 | Experimental en gatos | Arch Virol | Zidovudina no evitó la infección, pero redujo el título viral plasmático a las 2 semanas; el efecto no se mantuvo |
| [8381867](https://pubmed.ncbi.nlm.nih.gov/8381867/) | 1993 | Experimental en gatos | J Acquir Immune Defic Syndr | Terapia profiláctica previno la viremia temprana y la caída de linfocitos, pero no la infección primaria |
| [7749786](https://pubmed.ncbi.nlm.nih.gov/7749786/) | 1995 | Experimental en gatos | J Acquir Immune Defic Syndr Hum Retrovirol | La supresión temprana de la viremia no modificó la diseminación de la infección; CD4 más altos en tratados |
| [10952586](https://pubmed.ncbi.nlm.nih.gov/10952586/) | 2000 | Experimental en gatos jóvenes | Antimicrob Agents Chemother | La terapia antiviral redujo la carga viral, pero no evitó la involución tímica |
| [1363008](https://pubmed.ncbi.nlm.nih.gov/1363008/) | 1992 | Estudio en gatos con síntomas clínicos | Vet Immunol Immunopathol | Evaluación de eficacia y efectos secundarios de AZT y PMEA en gatos infectados naturalmente con FIV y FeLV |
| [2163339](https://pubmed.ncbi.nlm.nih.gov/2163339/) | 1990 | Estudio veterinario de toxicidad | Fundam Appl Toxicol | Evaluación de la toxicidad de la zidovudina en gatos infectados con el virus de la leucemia felina |
| [2178336](https://pubmed.ncbi.nlm.nih.gov/2178336/) | 1990 | Estudio veterinario (combinación) | Antimicrob Agents Chemother | Interferón-α con zidovudina en gatos con síndrome de inmunodeficiencia inducido por FeLV |
| [8820595](https://pubmed.ncbi.nlm.nih.gov/8820595/) | 1995 | Revisión | Semin Vet Med Surg (Small Anim) | Manejo de gatos infectados con retrovirus, incluida la terapia antiviral con zidovudina |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19237 | RETROVIR IV PARA INFUSION | SOLUCION INYECTABLE | ZIDOVUDINA | Vigente |
| 19974944 | ZIDOVUDINA SOLUCION ORAL 10 MG/ML. | SOLUCION ORAL | ZIDOVUDINA | Temp. no comerc - Vigente |
| 20063923 | LAVUZID® | TABLETA | LAMIVUDINA Y ZIDOVUDINA | Temp. no comerc - Vigente |
| 20065187 | ZIDO H ® SOLUCION ORAL 10MG/ML | SOLUCION ORAL | ZIDOVUDINA | Temp. no comerc - Vigente |
| 20064177 | ZIDO H®300MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | ZIDOVUDINA | Temp. no comerc - Vigente |

Se muestran 5 de 6 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-zidovudine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Zidovudine los datos contienen 6 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | GLAXOSMITHKLINE COLOMBIA S.A | 1 |
| Descripción ATC | ZIDOVUDINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-zidovudine-1 -->

## Consideraciones de Seguridad

**Contraindicaciones y condiciones de riesgo (según el grafo de conocimiento del modelo, no texto de prospecto):**
- Hepáticas: insuficiencia hepática, enfermedad hepática, hígado graso, esteatohepatitis no alcohólica
- Renales y biliares: enfermedad renal, enfermedad de la vesícula biliar, piouréter
- Pancreáticas: pancreatitis
- Hematológicas: neutropenia, agranulocitosis, anemia, anemia macrocítica
- Musculares: miopatía, enfermedades musculares, enfermedad del músculo esquelético, dermatomiositis, miositis, parálisis periódica familiar
- Metabólicas: acidosis láctica, hipertrigliceridemia, obesidad, obesidad monogénica

**Interacciones Farmacológicas** (100 interacciones registradas; principales):
- Moderadas: anfotericina B (y sus formulaciones lipídicas y de sulfato de colesterilo), corticoides (betametasona, budesonida, dexametasona, hidrocortisona, prednisolona, prednisona, triamcinolona), naltrexona, rosuvastatina, simvastatina, orlistat
- Menores: cimetidina, claritromicina
- Nivel desconocido: pantoprazol, morfina, metformina, omeprazol

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia para esta indicación es solo preclínica y veterinaria (L4), sin ensayos clínicos, y la enfermedad predicha no afecta a humanos, por lo que no hay valor de reposicionamiento terapéutico. Además, el medicamento está comercializado en Colombia y cuenta con 2 registros sanitarios vigentes.

**Para avanzar se necesita:**
- Aclarar si existe un objetivo veterinario o de modelo animal que justifique continuar, ya que no hay una indicación humana nueva
- Datos del mecanismo de acción (MOA) desde fuentes como DrugBank
- Advertencias y contraindicaciones del prospecto en INVIMA
- Revisar la toxicidad hematológica reportada en gatos (PMID 2163339)
- Considerar, como alternativa, las otras indicaciones predichas con mayor respaldo clínico: **VIH congénito** y **complejo relacionado con el SIDA** (nivel L1, ensayos de Fase 3 completados, recomendación "Proceed with Guardrails"). Corresponden a usos históricos ya establecidos del VIH y no a un reposicionamiento novedoso. Requerirían protecciones por mielotoxicidad y por su desplazamiento por la terapia antirretroviral combinada moderna.

<!-- review:begin co-lic-20261105-zidovudine-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Requerirían protecciones por mielotoxicidad, desplazamiento por la terapia antirretroviral combinada moderna y estado de mercado cancelado" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se reformuló el texto que quedó tras la eliminación para que la frase se lea completa. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-zidovudine-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-25 | «Requerirían protecciones por mielotoxicidad, desplazamiento …» → «Requerirían protecciones por mielotoxicidad y por su desplaz…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Retrovir (zidovudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6df09f15-b102-431c-adde-d7aeef6f5d84) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

