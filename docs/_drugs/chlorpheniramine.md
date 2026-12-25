---
layout: default
title: Chlorpheniramine
parent: Solo Predicción del Modelo (L5)
nav_order: 153
evidence_level: L5
indication_count: 1
monitor_inn: "Chlorpheniramine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-23
description: "Chlorpheniramine: nueva indicación predicha, enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: al menos 20"
---

# Chlorpheniramine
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

## Clorfeniramina: antagonista del receptor H1 de histamina → enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Clorfeniramina es un antihistamínico que bloquea el receptor H1 y se encuentra en productos combinados para el resfriado común.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de la cavidad nasal (nasal cavity disease)**,
pero hasta ahora no hay ensayos clínicos registrados y solo **8 publicaciones**, todas preclínicas o de fisiopatología, que se relacionan con esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0,9953 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-chlorpheniramine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS; PREPARACIONES DE OTRAS COMBINACIONES PARA EL RESFRIADO COMÚN; IBUPROFENO. DEXTROMETORFANO BROMHIDRATO. FENILEFRINA CLORHIDRATO. CLORFENIRAMINA MALEATO" El texto anterior era la indicación o el ATC de un producto de varios componentes (PAX® CALIENTE NOCHE GRANULADO SABORA PANELA LIMÓN Y SABOR A ), en el que Chlorpheniramine es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-chlorpheniramine-1 -->

## ¿Por qué es Razonable esta Predicción?

Clorfeniramina actúa como antagonista del receptor H1 de histamina (gen HRH1). Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para codeine phosphate and chlorpheniramine maleate (combinación que contiene Chlorpheniramine) (traducción no oficial): «Clorfeniramina La clorfeniramina es un antihistamínico (antagonista del receptor H 1) derivado de la propilamina, de la clase de las alquilaminas, que también posee actividad anticolinérgica y sedante.» Texto original en inglés: "Chlorpheniramine Chlorpheniramine is a propylamine derivative antihistamine (H 1 -receptor antagonist) of the alkylamine class that also possesses anticholinergic and sedative activity." ([DailyMed: Tuxarin (codeine phosphate and chlorpheniramine maleate) prescribing information, Mainpointe Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7cfab67-6087-4ab4-b7cd-4f9295413180), versión del 2024-01-10; consultado el 2026-11-19).

Este efecto es coherente con su presencia en productos combinados para el resfriado común y la rinitis alérgica. Mecanísticamente, por tanto, podría ser aplicable a enfermedades de la cavidad nasal.

Sin embargo, "enfermedad de la cavidad nasal" es un término amplio e inespecífico. Antes de cualquier evaluación conviene acotarlo a una condición definida, por ejemplo la rinitis alérgica. Además, la literatura disponible son modelos animales (gato, perro, rata) de congestión nasal y rinitis alérgica, y un estudio de fisiopatología; no aportan evidencia clínica sobre clorfeniramina en esta enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10582118](https://pubmed.ncbi.nlm.nih.gov/10582118/) | 1999 | Estudio animal preclínico | Am J Rhinol | El bloqueo combinado de receptores H1 (clorfeniramina) y H3 produjo descongestión nasal en un modelo felino de congestión |
| [10582116](https://pubmed.ncbi.nlm.nih.gov/10582116/) | 1999 | Estudio animal preclínico | Am J Rhinol | Caracterización de la resistencia y geometría nasal con rinometría de presión y acústica en un modelo felino de congestión nasal |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | Estudio animal preclínico | Am J Rhinol | Modelo de congestión nasal alérgica en perros sensibilizados a ambrosía, medido por rinometría acústica |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | Estudio animal preclínico | J Pharmacol Toxicol Methods | Caracterización farmacológica de un modelo canino crónico y no invasivo de congestión nasal |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | Estudio animal preclínico | Am J Rhinol | Rinometría acústica en perros como modelo de congestión nasal inducida por el compuesto 48/80 |
| [10822083](https://pubmed.ncbi.nlm.nih.gov/10822083/) | 2000 | Estudio animal preclínico | Immunopharmacology | Nuevo modelo de rinitis alérgica en ratas y evaluación de antagonistas H1 |
| [1705288](https://pubmed.ncbi.nlm.nih.gov/1705288/) | 1990 | Estudio animal preclínico | J Pharmacobiodyn | Modelo de rinitis alérgica en rata Brown Norway y evaluación de fármacos antialérgicos |
| [2923378](https://pubmed.ncbi.nlm.nih.gov/2923378/) | 1989 | Fisiopatología | Am Rev Respir Dis | Origen de las proteínas en las secreciones nasales inducidas por histamina en sujetos atópicos y no atópicos |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19391 | DOCEFAL TOSUS | JARABE | CLORFENAMINA COMBINACIONES | Vigente |
| 19721 | PAX® CALIENTE NOCHE GRANULADO SABORA PANELA LIMÓN Y SABOR A LIMON | GRANULOS | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 19906457 | DOLEX® CONTRA LOS SINTOMAS DE LA GRIPA TABLETAS. | TABLETA | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 19909497 | CLARIGRIP® TABLETAS. | TABLETA | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 19940383 | CLORFENIRAMINA JARABE | JARABE | CLORFENAMINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-chlorpheniramine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista de registros puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra y que los datos de este informe solo incluyen parte de los registros. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-chlorpheniramine-1 -->

<!-- review:begin co-lf-20261225-chlorpheniramine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Chlorpheniramine los datos contienen 20 registro(s): 18 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | JARABE | 5 |
| Forma farmacéutica | TABLETA | 5 |
| Forma farmacéutica | CAPSULA BLANDA | 3 |
| Forma farmacéutica | GRANULOS | 2 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Forma farmacéutica | POLVO PARA RECONSTITUIR A SOLUCION ORAL | 1 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 3 |
| Titular del registro | LABORATORIO INTERNACIONAL DE COLOMBIA S.A.S - LABINCO S.A.S | 2 |
| Titular del registro | INVERSIONES COMERFAR LTDA. | 2 |
| Titular del registro | PROCAPS S.A. | 2 |
| Titular del registro | EUROFARMA COLOMBIAS.A.S | 1 |
| Titular del registro | HALEON COLOMBIA S.A.S | 1 |
| Titular del registro | otros 7 valor(es) | 7 |
| Descripción ATC | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | 11 |
| Descripción ATC | CLORFENAMINA | 4 |
| Descripción ATC | CLORFENAMINA COMBINACIONES | 1 |
| Descripción ATC | PREPARACIONES DE OTRAS COMBINACIONES PARA EL RESFRIADO COMÚN | 1 |
| Descripción ATC | otros 1 valor(es) | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 18 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-chlorpheniramine-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en modelos animales y estudios de fisiopatología, sin ensayos clínicos ni estudios que evalúen clorfeniramina en humanos para esta enfermedad. Además, la indicación predicha es demasiado amplia para evaluarse tal cual.

**Para avanzar se necesita:**
- Acotar la indicación a una condición definida (por ejemplo, rinitis alérgica)
- Datos clínicos (ensayos o estudios observacionales) de clorfeniramina en la condición acotada
- Datos detallados del mecanismo de acción
- Advertencias y contraindicaciones del prospecto aprobado por INVIMA
- Verificación de la compatibilidad de vías de administración

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tuxarin (codeine phosphate and chlorpheniramine maleate) prescribing information, Mainpointe Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7cfab67-6087-4ab4-b7cd-4f9295413180) |
| 2026-11-24 | Eliminado: "La lista de registros puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Indicación Original: «PARACETAMOL COMBINACIONES EXCLUYENDO SIC» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «PARACETAMOL COMBINACIONES EXCLUYENDO SIC» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 18 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

