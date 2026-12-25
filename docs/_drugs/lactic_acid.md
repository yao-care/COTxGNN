---
layout: default
title: Lactic Acid
parent: Solo Predicción del Modelo (L5)
nav_order: 371
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-23
monitor_inn: "lactic acid"
predicted_indications: ["atypical coarctation of aorta", "aortic malformation", "non-syndromic esophageal malformation", "amenorrhea (disease)", "dry eye syndrome"]
description: "Lactic Acid: nueva indicación predicha, Coartacion atipica de la aorta (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: 3 (vigentes: 3)"
---

# Lactic Acid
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

## Ácido láctico: Coartacion atipica de la aorta
{: .text-alpha }

## Resumen en Una Frase

Los registros sanitarios colombianos asociados a este farmaco corresponden a soluciones topicas que combinan acido lactico con acido salicilico y a una capsula blanda de acetaminofen + naproxeno; la indicacion original registrada es la categoria de esta ultima ("Paracetamol, combinaciones excluyendo sicolepticos").
El modelo TxGNN predice que el acido lactico podria ser efectivo para **coartacion atipica de la aorta**, pero **no hay ensayos clinicos ni publicaciones** que respalden esta direccion.
Se trata de una prediccion puramente computacional (nivel de evidencia L5).

<!-- review:begin co-lic-20261125c-lactic_acid-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "El registro sanitario colombiano disponible para este farmaco corresponde a una combinacion de paracetamol (acetaminofen + naproxeno), cuya categoria de indicacion es "Paracetamol, combinaciones excluyendo sicolepticos"." Corregido según los datos del INVIMA (Código Único de Medicamentos): además de la cápsula blanda de acetaminofén + naproxeno, hay soluciones tópicas que combinan ácido láctico con ácido salicílico (COLLOPLUS®, KINOR NF). Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125c-lactic_acid-1 -->

---

## Resumen Rapido

| Item | Contenido |
|------|------|
| Indicacion Original | No consta en los datos locales |
| Nueva Indicacion Predicha | Coartacion atipica de la aorta |
| Puntaje de Prediccion TxGNN | 0.9959 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decision Recomendada | Hold |

<!-- review:begin co-lic-20261201y-lactic_acid-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicacion Original / Paracetamol, combinaciones excluyendo sicolepticos" El texto anterior era la indicación o el ATC de un producto de varios componentes (ACETAMINOFEN 325 MG + NAPROXENO 220MG), en el que Lactic Acid es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-lactic_acid-1 -->

---

## Por que es Razonable esta Prediccion?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Lactic Acid es (traducción no oficial): «Agente reductor del pH». Texto original en inglés: "pH lowering agent" ([ChEMBL CHEMBL1200559 (lactic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200559), CC BY-SA 3.0; consultado el 2026-11-20). La indicacion original registrada proviene de un registro asociado que corresponde a una capsula blanda de acetaminofen 325 mg y naproxeno 220 mg, por lo que no refleja el uso habitual del acido lactico como tal (un metabolito comun y agente regulador de pH); los demas registros asociados son soluciones topicas de acido lactico con acido salicilico.

<!-- review:begin co-lic-20261125c-lactic_acid-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "El unico registro sanitario asociado en Colombia corresponde a una capsula blanda que combina acetaminofen 325 mg y naproxeno 220 mg, por lo que la indicacion original registrada no refleja el uso habitual del acido lactico como tal (un metabolito comun y agente regulador de pH)." Corregido según los datos del INVIMA (Código Único de Medicamentos): la cápsula de acetaminofén + naproxeno no es el único registro asociado; también hay soluciones tópicas de ácido láctico con ácido salicílico. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125c-lactic_acid-2 -->

Los datos compilados para este informe no respaldan un vinculo mecanistico. La coartacion de la aorta es un defecto vascular estructural y no hay indicios de que el acido lactico pueda corregirlo. El puntaje del modelo es muy alto (0.9959), pero es solo una prediccion computacional sin ensayos ni literatura que la sustenten.

Por ello, esta prediccion debe considerarse una hipotesis sin fundamento mecanistico demostrado.

### Otras predicciones del modelo (todas de nivel L5, decision Hold)

| Posicion | Indicacion predicha | Puntaje TxGNN | Ensayos | Publicaciones | Comentario |
|------|------|------|------|------|------|
| 2 | Malformacion aortica | 0.9935 | 0 | 14 | La literatura solo tiene relacion de palabras clave (cirugia cardiaca congenita, dispositivos biodegradables, lactato como marcador de perfusion); ninguna evalua el acido lactico como terapia |
| 3 | Malformacion esofagica no sindromica | 0.9923 | 0 | 0 | Defecto del desarrollo de tratamiento quirurgico; sin papel farmacologico plausible |
| 4 | Amenorrea | 0.9916 | 0 | 1 | Un estudio observacional en babuinos sobre microbiota vaginal; no demuestra efecto terapeutico |
| 5 | Sindrome de ojo seco | 0.9913 | 0 | 6 | Ningun estudio prueba el acido lactico como tratamiento; los acidos topicos podrian irritar la superficie ocular |

---

## Evidencia de Ensayos Clinicos

Actualmente no hay ensayos clinicos relacionados registrados.

---

## Evidencia de Literatura

Para la indicacion principal (coartacion atipica de la aorta) no hay literatura relacionada disponible. A modo de referencia, la segunda prediccion (malformacion aortica) tiene publicaciones recuperadas, aunque solo guardan relacion por palabras clave:

| PMID | Ano | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [23791497](https://pubmed.ncbi.nlm.nih.gov/23791497/) | 2013 | ECA | J Cardiothorac Vasc Anesth | Estrategia combinada de ultrafiltracion en cirugia cardiaca pediatrica; no evalua acido lactico |
| [3367436](https://pubmed.ncbi.nlm.nih.gov/3367436/) | 1988 | Preclinico (animal) | J Vasc Surg | Metabolismo de la pared aortica y aterosclerosis en conejos con coartacion |
| [25157439](https://pubmed.ncbi.nlm.nih.gov/25157439/) | 2015 | Preclinico (animal) | Catheter Cardiovasc Interv | Stent biodegradable de acido poli-L-lactico en aorta descendente de conejo |
| [31714687](https://pubmed.ncbi.nlm.nih.gov/31714687/) | 2020 | Serie de casos | Catheter Cardiovasc Interv | Dispositivo biodegradable de PLLA para cierre de comunicacion interauricular |
| [32382764](https://pubmed.ncbi.nlm.nih.gov/32382764/) | 2020 | Reporte de casos | Pediatr Cardiol | Microplacas absorbibles de PLLA para broncomalacia en cardiopatia congenita |

Estos estudios usan acido poli-L-lactico como material de dispositivos o el lactato como marcador, no como tratamiento farmacologico.

---

## Informacion de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19995450 | COLLOPLUS® SOLUCION | SOLUCION TOPICA | SALICILICO ACIDO | Vigente |
| 20003378 | KINOR NF | SOLUCION TOPICA | SALICILICO ACIDO | Vigente |
| 20167956 | ACETAMINOFEN 325 MG + NAPROXENO 220MG | CAPSULA BLANDA | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-lactic_acid-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Lactic Acid los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION TOPICA | 2 |
| Forma farmacéutica | CAPSULA BLANDA | 1 |
| Titular del registro | GRÜNENTHAL COLOMBIANA S.A. | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Titular del registro | PROCAPS S.A. | 1 |
| Descripción ATC | SALICILICO ACIDO | 2 |
| Descripción ATC | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-lactic_acid-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacologicas:** se identificaron 17 interacciones, todas de nivel moderado o leve.

- **Moderadas (10):** doxiciclina, acido acetilsalicilico, tetraciclina, minociclina, efedrina, efedrina (nasal), pseudoefedrina, demeclociclina, oxitetraciclina y salicilato de sodio.
- **Leves (7):** clorpropamida, tolazamida, glipizida, gliburida, acetohexamida, tolbutamida y metotrexato.

No se dispone de datos de advertencias ni contraindicaciones del prospecto. Consultar el prospecto para informacion adicional de seguridad.

---

## Conclusion y Proximos Pasos

**Decision: Hold**

**Justificacion:**
La prediccion tiene un puntaje alto, pero no cuenta con ensayos clinicos ni literatura que evalue el acido lactico como terapia, y no existe un vinculo mecanistico plausible con una malformacion vascular estructural.

<!-- review:begin co-lic-20261105-lactic_acid-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La prediccion tiene un puntaje alto, pero no cuenta con ensayos clinicos ni literatura que evalue el acido lactico como terapia, y no existe un vinculo mecanistico plausible con una malformacion vascular estructural. Ademas, el unico registro sanitario en Colombia esta cancelado y corresponde a una combinacion distinta." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-lactic_acid-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de accion (por ejemplo, desde DrugBank)
- Prospecto con advertencias y contraindicaciones (INVIMA)
- Aclarar la discrepancia entre el farmaco (acido lactico) y el producto registrado (acetaminofen + naproxeno)
- Evidencia preclinica o mecanistica que sustente un papel del acido lactico en la indicacion predicha
- Evaluar si alguna de las otras predicciones (por ejemplo, ojo seco) tiene una base biologica mas plausible, con revision previa de seguridad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ademas, el unico registro sanitario en Colombia esta cancelado y corresponde a una combinacion distinta" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-20 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200559 (lactic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200559) |
| 2026-11-25 | Registros asociados corregidos: además de la cápsula de acetaminofén + naproxeno, soluciones tópicas de ácido láctico con ácido salicílico | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | Registros asociados corregidos: además de la cápsula de acetaminofén + naproxeno, soluciones tópicas de ácido láctico con ácido salicílico | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Indicacion Original: «Paracetamol, combinaciones excluyendo si» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «Paracetamol, combinaciones excluyendo si» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

