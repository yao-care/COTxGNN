---
layout: default
title: Etonogestrel
parent: Solo Predicción del Modelo (L5)
nav_order: 269
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "ETONOGESTREL"
predicted_indications: ["amenorrhea (disease)", "breast fibrocystic disease", "blunt duct adenosis of breast", "apocrine adenosis of breast", "benign mammary dysplasia"]
description: "Etonogestrel: nueva indicación predicha, Amenorrea (amenorrhea (disease)) (nivel de evidencia L5). Indicación original: PROGESTÁGENO+ESTRÓGENO"
---

# Etonogestrel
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

## Etonogestrel: Amenorrea (amenorrhea (disease))
{: .text-alpha }

## Resumen en Una Frase

Etonogestrel es un progestágeno.
El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero actualmente hay **0 ensayos clínicos** y **1 publicación** (sin relación real con el tema) que respaldan esta dirección.

<!-- review:begin co-lic-20261105-etonogestrel-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Etonogestrel es un progestágeno que en Colombia contó con un registro sanitario como sistema de liberación (anillo), clasificado como "progestágeno+estrógeno"." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-etonogestrel-3 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PROGESTÁGENO+ESTRÓGENO |
| Nueva Indicación Predicha | Amenorrea (amenorrhea (disease)) |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Etonogestrel (traducción no oficial): «El efecto anticonceptivo de NEXPLANON se logra mediante la supresión de la ovulación, el aumento de la viscosidad del moco cervical y alteraciones en el endometrio.» Texto original en inglés: "The contraceptive effect of NEXPLANON is achieved by suppression of ovulation, increased viscosity of the cervical mucus, and alterations in the endometrium." ([DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594), versión del 2026-05-28; consultado el 2026-11-19). Según la información conocida, etonogestrel es un progestágeno que suprime la ovulación y adelgaza el endometrio. Su uso como anticonceptivo hormonal está documentado.

La amenorrea es un efecto bien conocido de los progestágenos, por lo que la asociación es biológicamente plausible. Sin embargo, la amenorrea es un **patrón de sangrado resultante del efecto del fármaco**, no una enfermedad que el fármaco trate. El puntaje alto del modelo probablemente refleja esta asociación y no una verdadera indicación terapéutica.

La única publicación vinculada (PMID 33430924) trata sobre BIO101 en COVID-19 y no guarda relación con etonogestrel ni con amenorrea; parece una coincidencia espuria.

Otras predicciones del modelo (todas con evidencia L5, sin ensayos ni literatura): enfermedad fibroquística de la mama (0.9961), adenosis de conductos romos (0.9929), adenosis apocrina (0.9929) y displasia mamaria benigna (0.9921). Su base es una hipótesis teórica de antagonismo de la proliferación mamaria inducida por estrógenos, y la dirección del efecto es incierta, ya que los anticonceptivos hormonales pueden empeorar o mejorar los síntomas mamarios.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33430924](https://pubmed.ncbi.nlm.nih.gov/33430924/) | 2021 | ECA (protocolo) | Trials | Protocolo de estudio de BIO101 para prevenir el deterioro respiratorio en COVID-19. No guarda relación con etonogestrel ni amenorrea. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19969493 | IMPLANON NXT 68 MG | IMPLANTE | ETONOGESTREL | Vigente |
| 19987333 | NUVARING®ANILLO VAGINAL | SISTEMAS DE LIBERACION | ANILLO VAGINAL CON PROGESTAGENO Y ESTROGENO | Vigente |
| 20128300 | EXELRING ® | SISTEMAS DE LIBERACION | PROGESTÁGENO+ESTRÓGENO | Vigente |
| 20168885 | MICROGYNON RING | SISTEMAS DE LIBERACION | PROGESTÁGENO+ESTRÓGENO | Vigente |
| 20177543 | STANIA | SISTEMAS DE LIBERACION | PROGESTÁGENO+ESTRÓGENO | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-etonogestrel-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Etonogestrel los datos contienen 5 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SISTEMAS DE LIBERACION | 4 |
| Forma farmacéutica | IMPLANTE | 1 |
| Titular del registro | N.V.ORGANON | 1 |
| Titular del registro | N.V. ORGANON | 1 |
| Titular del registro | EXELTIS S. A.S. | 1 |
| Titular del registro | ADIUM SAS | 1 |
| Titular del registro | LABORATORIOS SYNTHESIS S.A.S. | 1 |
| Descripción ATC | PROGESTÁGENO+ESTRÓGENO | 3 |
| Descripción ATC | ETONOGESTREL | 1 |
| Descripción ATC | ANILLO VAGINAL CON PROGESTAGENO Y ESTROGENO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-etonogestrel-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto de prospecto): hipertensión, epilepsia, trastornos de ansiedad, porfiria, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, lupus eritematoso sistémico, asma, diabetes mellitus y cetoacidosis diabética, hipertrigliceridemia, hiperlipidemia, carcinoma de mama femenino, tromboflebitis, migraña, enfermedad coronaria y obesidad.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total; las principales listadas son de nivel moderado e incluyen antidiabéticos (acarbosa, metformina, glimepirida, clorpropamida, inhibidores de SGLT2 como canagliflozina, dapagliflozina y empagliflozina, inhibidores de DPP-4 como alogliptina y saxagliptina, agonistas de GLP-1 como albiglutida, dulaglutida y semaglutida, e insulinas), además de aprepitant, claritromicina y linaclotida.

Para el resto de la información de seguridad, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (L5): no hay ensayos clínicos, la única publicación es irrelevante y la amenorrea es un efecto del fármaco, no una enfermedad a tratar.

<!-- review:begin co-lic-20261105-etonogestrel-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se apoya solo en el puntaje del modelo (L5): no hay ensayos clínicos, la única publicación es irrelevante y la amenorrea es un efecto del fármaco, no una enfermedad a tratar. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-etonogestrel-1 -->

**Para avanzar se necesita:**
- Replantear si la amenorrea es una indicación terapéutica válida o solo un efecto esperado del fármaco.
- Obtener el prospecto de INVIMA para completar advertencias y contraindicaciones (bloqueante para el tamizaje de seguridad).
- Obtener datos del mecanismo de acción desde DrugBank.
- Buscar literatura y ensayos clínicos realmente relacionados con etonogestrel en las condiciones predichas (por ejemplo, enfermedad mamaria benigna).
- Evaluar la compatibilidad de vía de administración y la situación regulatoria actual.

<!-- review:begin co-lic-20261105-etonogestrel-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la compatibilidad de vía de administración y la situación regulatoria actual, dado que el registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-etonogestrel-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "que en Colombia contó con un registro sanitario como sistema de liberación (anillo), clasificado como "progestágeno+estrógeno"" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

