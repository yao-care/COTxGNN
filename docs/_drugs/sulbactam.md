---
layout: default
title: Sulbactam
parent: Solo Predicción del Modelo (L5)
nav_order: 593
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Sulbactam: nueva indicación predicha, Artritis bacteriana (nivel de evidencia L5). Indicación original: Ampicilina e inhibidor enzimático"
monitor_inn: "SULBACTAM"
predicted_indications: ["bacterial arthritis"]
---

# Sulbactam
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Sulbactam: De Ampicilina con Inhibidor Enzimático a Artritis Bacteriana
{: .text-alpha }

## Resumen en Una Frase

Sulbactam es un inhibidor de betalactamasas que se utiliza junto con ampicilina; su registro sanitario en Colombia lo describe como "ampicilina e inhibidor enzimático".
El modelo TxGNN predice que podría ser efectivo para **artritis bacteriana**, pero no hay ensayos clínicos registrados y la literatura recuperada (19 publicaciones) es en su mayoría antigua, de casos clínicos o indirecta.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ampicilina e inhibidor enzimático |
| Nueva Indicación Predicha | Artritis bacteriana |
| Puntaje de Predicción TxGNN | 0.9979 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 8) |
| Número de Registros Sanitarios | 8 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para ampicillin and sulbactam (combinación que contiene Sulbactam) (traducción no oficial): «En estudios bioquímicos con sistemas bacterianos libres de células se ha demostrado que una amplia variedad de betalactamasas presentes en microorganismos resistentes a las penicilinas y las cefalosporinas son inhibidas de forma irreversible por el sulbactam. Aunque el sulbactam por sí solo posee escasa actividad antibacteriana útil, excepto frente a las Neisseriaceae, los estudios con organismos enteros han demostrado que el sulbactam restablece la actividad de la ampicilina frente a cepas productoras de betalactamasas.» Texto original en inglés: "A wide range of beta-lactamases found in microorganisms resistant to penicillins and cephalosporins have been shown in biochemical studies with cell free bacterial systems to be irreversibly inhibited by sulbactam. Although sulbactam alone possesses little useful antibacterial activity except against the Neisseriaceae, whole organism studies have shown that sulbactam restores ampicillin activity against beta-lactamase producing strains." ([DailyMed: ampicillin and sulbactam prescribing information, Avenacy, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4446d4c8-056d-4bc3-8f58-21255b063398), versión del 2026-11-12; consultado el 2026-11-19). Según el conocimiento farmacológico general, sulbactam es un inhibidor irreversible de betalactamasas que se combina con ampicilina para ampliar su espectro frente a bacterias productoras de estas enzimas. Además, tiene actividad intrínseca contra *Acinetobacter baumannii* mediante la unión a proteínas fijadoras de penicilina (PBP).

La artritis bacteriana (séptica) está causada principalmente por *Staphylococcus aureus*, estreptococos y bacilos gramnegativos, algunos de los cuales producen betalactamasas. El vínculo mecanístico es plausible. Cabe señalar que esta predicción es más una continuación del uso antibacteriano original que un reposicionamiento propiamente dicho, lo cual es coherente con el puntaje elevado del modelo.

Este razonamiento se basa en farmacología general y no en el registro suministrado, por lo que debe confirmarse con fuentes primarias.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se priorizaron los estudios con diseño comparativo o clínico sobre casos aislados e informes indirectos.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2677956](https://pubmed.ncbi.nlm.nih.gov/2677956/) | 1989 | Estudio comparativo aleatorizado | Pediatr Infect Dis J | Ampicilina/sulbactam vs. ceftriaxona en infecciones de tejidos blandos y esqueléticas en niños (incluye 11 casos de artritis supurativa) |
| [3026009](https://pubmed.ncbi.nlm.nih.gov/3026009/) | 1986 | Estudio abierto comparativo aleatorizado | Rev Infect Dis | Sulbactam + ampicilina vs. cefotaxima en infecciones de hueso, articulación y tejidos blandos; curación o mejoría clínica en los 13 pacientes del grupo de sulbactam/ampicilina |
| [3026018](https://pubmed.ncbi.nlm.nih.gov/3026018/) | 1986 | Estudio clínico | Rev Infect Dis | Tratamiento secuencial con sulbactam/ampicilina parenteral y sultamicilina oral en 9 niños con osteomielitis o artritis séptica; patógenos identificados sensibles a la combinación |
| [3252119](https://pubmed.ncbi.nlm.nih.gov/3252119/) | 1988 | Estudio clínico | Mikrobiyol Bul | Ampicilina y sulbactam en 84 pacientes con infecciones diversas, incluidos 5 con artritis séptica y osteomielitis |
| [1745624](https://pubmed.ncbi.nlm.nih.gov/1745624/) | 1991 | Comparación in vitro / revisión | Pharmacotherapy | Comparación de actividad in vitro y eficacia clínica de ampicilina-sulbactam y ticarcilina-clavulánico |
| [36804370](https://pubmed.ncbi.nlm.nih.gov/36804370/) | 2023 | Revisión | Int J Antimicrob Agents | Uso fuera de indicación frente a recomendaciones formales de antibióticos en infecciones por bacterias multirresistentes |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | Cohorte retrospectiva | Clin Lab | Distribución de patógenos y resistencia antimicrobiana en infecciones óseas y articulares en niños pequeños |
| [9263167](https://pubmed.ncbi.nlm.nih.gov/9263167/) | 1997 | Reporte de caso | J Rheumatol | Artritis por *Pasteurella multocida* tras mordedura de gato, tratada con ampicilina/sulbactam con resolución de la infección |
| [36550469](https://pubmed.ncbi.nlm.nih.gov/36550469/) | 2022 | Reporte de caso | BMC Infect Dis | Hiperamonemia en artritis por *Ureaplasma parvum* |
| [36533253](https://pubmed.ncbi.nlm.nih.gov/36533253/) | 2022 | Reporte de caso | Infect Drug Resist | Artritis recurrente por *Brucella melitensis* |

**Nota:** varios de los resultados recuperados tienen relación solo indirecta con el tema (por ejemplo, un caso de hemoptisis, un estudio de citotoxicidad en condrocitos caninos y un trabajo de optimización de antibióticos). Según los títulos y resúmenes disponibles, ninguna publicación confirma un ensayo controlado de sulbactam específicamente para artritis bacteriana.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19931216 | AMPICILINA Y SULBACTAM 1.5 G. | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |
| 20036512 | AMPIDELT® | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |
| 20125217 | BIOSABACTAM® 1.5 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |
| 20166596 | AUROPENNZ 3.0 G POLVO ESTERIL PARAINYECCIÓN | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |
| 27259 | UNASYN INYECTABLE 1.5 G. | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | AMPICILINA E INHIBIDOR ENZIMATICO | Vigente |

Se muestran 5 de 8 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Pueden existir otros productos de ampicilina-sulbactam comercializados con registros distintos; esto debe verificarse.

<!-- review:begin co-lic-20261105-sulbactam-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros pertenecen a EUGIA PHARMA SPECIALITIES LIMITED y están cancelados. Pueden existir otros productos de ampicilina-sulbactam comercializados con registros distintos; esto debe verificarse." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulbactam-1 -->

---

<!-- review:begin co-lf-20261225-sulbactam-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Sulbactam los datos contienen 8 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 4 |
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | FARMALOGICA S.A | 1 |
| Titular del registro | LABORATORIOS DELTA S.A.S. | 1 |
| Titular del registro | BIOSELECT S.A.C.I. | 1 |
| Titular del registro | EUGIA PHARMA SPECIALITIES LIMITED | 1 |
| Titular del registro | PFIZER S.A.S. | 1 |
| Descripción ATC | AMPICILINA E INHIBIDOR ENZIMATICO | 5 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-sulbactam-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no provienen del prospecto):** enfermedad renal, piouréter, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal, mononucleosis infecciosa y síndrome de infección crónica por virus de Epstein-Barr.

No se dispone de información de advertencias o contraindicaciones del prospecto, ni de interacciones farmacológicas registradas. Consultar el prospecto para información de seguridad complementaria.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La plausibilidad mecanística es alta y el puntaje del modelo es elevado, pero se trata esencialmente de una extensión del uso antibacteriano existente. La evidencia es L3 (estudios pequeños y antiguos, reportes de caso y apoyo indirecto), no hay ensayos clínicos registrados y falta la revisión de seguridad del prospecto.

<!-- review:begin co-lic-20261105-sulbactam-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "La evidencia es L3 (estudios pequeños y antiguos, reportes de caso y apoyo indirecto), no hay ensayos clínicos registrados, los registros sanitarios locales están cancelados y falta la revisión de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulbactam-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), lo cual es un requisito previo para el tamizaje de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Verificar si existen otros productos de ampicilina-sulbactam vigentes en Colombia.
- Revisar la literatura para confirmar estudios controlados de sulbactam en artritis bacteriana y descartar los resultados irrelevantes.
- Evaluar los patrones de resistencia locales de los patógenos causantes de artritis séptica.
- Considerar las contraindicaciones del grafo de conocimiento (en particular la enfermedad renal y la colitis por *C. difficile*) en cualquier plan de evaluación.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros pertenecen a EUGIA PHARMA SPECIALITIES LIMITED y están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | «La evidencia es L3 (estudios pequeños y antiguos, reportes d…» → «La evidencia es L3 (estudios pequeños y antiguos, reportes d…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ampicillin and sulbactam prescribing information, Avenacy, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4446d4c8-056d-4bc3-8f58-21255b063398) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

