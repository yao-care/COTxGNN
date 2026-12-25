---
layout: default
title: Pseudoephedrine
parent: Solo Predicción del Modelo (L5)
nav_order: 543
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-23
description: "Pseudoephedrine: nueva indicación predicha, Enfermedad de la cavidad nasal (nivel de evidencia L5). Indicación original: Combinaciones de paracetamol excluyendo psicolépticos"
monitor_inn: "pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
---

# Pseudoephedrine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Pseudoefedrina: De Combinaciones Antigripales a Enfermedad de la Cavidad Nasal
{: .text-alpha }

## Resumen en Una Frase

La pseudoefedrina es un descongestionante simpaticomimético que, en Colombia, se registró en productos combinados (con paracetamol) para el tratamiento sintomático de cuadros gripales.
El modelo TxGNN predice que podría ser efectiva para **enfermedad de la cavidad nasal**, pero **no hay ensayos clínicos registrados** y solo hay **7 publicaciones** (una revisión, un estudio farmacológico comparativo y varios modelos animales) que apoyan esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Combinaciones de paracetamol excluyendo psicolépticos |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal |
| Puntaje de Predicción TxGNN | 0.9975 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 7 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 7) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Pseudoephedrine es (traducción no oficial): «Agente liberador a través del transportador de noradrenalina». Texto original en inglés: "Norepinephrine transporter releasing agent" ([ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483), CC BY-SA 3.0; consultado el 2026-12-01). Según el conocimiento farmacológico general, la pseudoefedrina es un simpaticomimético indirecto: libera norepinefrina y estimula los receptores alfa-adrenérgicos de los vasos de la mucosa nasal, lo que produce vasoconstricción y reduce la inflamación de la mucosa. Es un mecanismo plausible y bien establecido para la congestión nasal.

La congestión nasal ya es el uso principal conocido de la pseudoefedrina y de sus combinaciones antigripales. Por ello, esta predicción se acerca más a una **confirmación de una indicación existente** que a un reposicionamiento genuino. El puntaje alto del modelo (0.9975) es coherente con esa farmacología.

Cabe señalar que el respaldo disponible es limitado: una revisión sobre rinitis no alérgica (2012), un estudio comparativo de descongestionantes orales y tópicos (fenilpropanolamina vs. d-pseudoefedrina, 2001) y varios modelos animales (perro y gato) de congestión nasal.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [22794679](https://pubmed.ncbi.nlm.nih.gov/22794679/) | 2012 | Revisión | Allergy Asthma Proc | Capítulo sobre rinitis no alérgica: síntomas de congestión, rinorrea y estornudos, con causas inflamatorias y no inflamatorias |
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | Estudio farmacológico comparativo | Am J Rhinol | Compara el efecto descongestionante oral y tópico de fenilpropanolamina y d-pseudoefedrina mediante rinometría acústica |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | Modelo animal (gato) | Am J Rhinol Allergy | Loratadina y montelukast combinados producen descongestión; también se evaluó la d-pseudoefedrina con y sin desloratadina |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | Modelo animal (perro) | Am J Rhinol | Modelo de congestión nasal alérgica en perros sensibilizados a ambrosía, medida con rinometría acústica |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | Modelo animal (perro) | J Pharmacol Toxicol Methods | Caracterización farmacológica de un modelo crónico no invasivo de congestión nasal |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | Modelo animal (perro) | Am J Rhinol | Rinometría acústica en perros como modelo para estudiar la congestión nasal |
| [24492651](https://pubmed.ncbi.nlm.nih.gov/24492651/) | 2014 | Estudio animal | J Pharmacol Exp Ther | Agonistas α2c-adrenérgicos selectivos en modelos animales de congestión nasal |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20013450 | ROSSFELJARABE | JARABE | PSEUDOEFEDRINA COMBINACIONES | Vigente |
| 20013677 | ROSSFELL® CAPSULAS | CAPSULA DURA | PSEUDOEFEDRINA COMBINACIONES | Vigente |
| 20018638 | TYPIREC ANTIGRIPAL | CAPSULA BLANDA | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 20018641 | NIOFEN® FLU FORTE CAPS | CAPSULA BLANDA | IBUPROFENO | Vigente |
| 20018642 | NIOFEN FLU CAPS | CAPSULA BLANDA | IBUPROFENO | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-pseudoephedrine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Pseudoephedrine los datos contienen 7 registro(s): 7 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA BLANDA | 4 |
| Forma farmacéutica | JARABE | 2 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | PROCAPS S.A. | 6 |
| Titular del registro | COLMED LTDA | 1 |
| Descripción ATC | PSEUDOEFEDRINA COMBINACIONES | 2 |
| Descripción ATC | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | 2 |
| Descripción ATC | IBUPROFENO | 2 |
| Descripción ATC | PSEUDOEFEDRINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 7 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-pseudoephedrine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto de prospecto): hipertensión, insuficiencia hepática, epilepsia, EPOC, úlcera gástrica y péptica, enfermedad renal, pancreatitis, enfermedad hepática y de la vesícula biliar, insuficiencia cardíaca congestiva, hipotiroidismo, enfermedad inflamatoria intestinal, diabetes mellitus y cetoacidosis diabética, hiperplasia prostática benigna, hipotensión, abuso de sustancias, trastornos de coagulación, rabdomiólisis, enfermedad coronaria y enfermedad cerebrovascular/accidente cerebrovascular.
- **Interacciones farmacológicas**: se identificaron 150 interacciones; las 20 primeras listadas son en su mayoría de nivel moderado, principalmente con antidiabéticos (acarbosa, acetohexamida, albiglutida, alogliptina, canagliflozina, clorpropamida, dapagliflozina, dulaglutida, empagliflozina, ertugliflozina, exenatida, glimepirida, glipizida, gliburida, insulinas), además de dietilpropión (moderada) y ácido ascórbico (menor).

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal (enfermedad de la cavidad nasal) es mecanísticamente plausible, pero corresponde en esencia a un uso ya conocido de la pseudoefedrina, no a un reposicionamiento nuevo. La evidencia es de nivel L4 (estudios farmacológicos y modelos animales, sin ensayos clínicos). Las otras predicciones (laringofaringitis aguda, urticaria alérgica) están en nivel L5 y no tienen respaldo directo; en la urticaria la literatura trata de antihistamínicos, no de pseudoefedrina.

<!-- review:begin co-lic-20261105-pseudoephedrine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La evidencia es de nivel L4 (estudios farmacológicos y modelos animales, sin ensayos clínicos) y ambos registros sanitarios colombianos están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pseudoephedrine-1 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), una brecha que bloquea el tamizaje de seguridad.
- Confirmar el mecanismo de acción en DrugBank.
- Aclarar el motivo de la cancelación de los registros sanitarios y la situación regulatoria vigente de la pseudoefedrina en Colombia.
- Definir si el objetivo es una indicación nueva o la confirmación de una existente, y buscar ensayos clínicos en humanos para la indicación nasal.
- Evaluar el perfil cardiovascular y de interacciones (hipertensión, diabetes, enfermedad coronaria) antes de cualquier uso ampliado.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y ambos registros sanitarios colombianos están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 7 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

