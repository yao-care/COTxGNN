---
layout: default
title: Golimumab
parent: Solo Predicción del Modelo (L5)
nav_order: 320
evidence_level: L5
indication_count: 2
monitor_inn: "GOLIMUMAB"
predicted_indications: ["hypermobility of coccyx", "Kummell disease"]
last_modified_at: 2026-11-24
description: "Golimumab: nueva indicación predicha, Hipermovilidad del coxis (hypermobility of coccyx) (nivel de evidencia L5). Indicación original: GOLIMUMAB"
---

# Golimumab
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

## Golimumab: anticuerpo monoclonal anti-TNF → hipermovilidad del coxis (hypermobility of coccyx)
{: .text-alpha }

## Resumen en Una Frase

Golimumab es un anticuerpo monoclonal dirigido contra el factor de necrosis tumoral (TNF), con registro sanitario en Colombia.
El modelo TxGNN predice que podría ser útil para **hipermovilidad del coxis (hypermobility of coccyx)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; la predicción se apoya solo en el puntaje del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | GOLIMUMAB |
| Nueva Indicación Predicha | Hipermovilidad del coxis (hypermobility of coccyx) |
| Puntaje de Predicción TxGNN | 0,9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Golimumab (traducción no oficial): «El golimumab es un anticuerpo monoclonal humano que se une tanto a la forma bioactiva soluble como a la transmembrana del TNFα humano. Esta interacción impide la unión del TNFα a sus receptores, con lo que inhibe la actividad biológica del TNFα (una proteína de tipo citocina).» Texto original en inglés: "Golimumab is a human monoclonal antibody that binds to both the soluble and transmembrane bioactive forms of human TNFα. This interaction prevents the binding of TNFα to its receptors, thereby inhibiting the biological activity of TNFα (a cytokine protein)." ([DailyMed: Simponi (golimumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f86cb4a7-c358-4136-ae57-b32bda9bba00), versión del 2026-11-02; consultado el 2026-11-19). Por su clase, golimumab es un anticuerpo que neutraliza el TNF, una citocina clave en procesos inflamatorios inmunomediados.

La hipermovilidad del coxis es una condición mecánica o estructural, y no hay un mecanismo claramente dependiente del TNF que la vincule con golimumab. La similitud con el uso original aún no ha sido evaluada.

Por lo tanto, la predicción descansa únicamente en un puntaje alto del modelo, sin respaldo mecanístico ni clínico demostrado. Debe considerarse una hipótesis exploratoria.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20018951 | SIMPONI® SOLUCIÓN INYECTABLE 50MG | SOLUCION INYECTABLE | GOLIMUMAB | Vigente |
| 20069677 | SIMPONI® IV | SOLUCION INYECTABLE | GOLIMUMAB | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-golimumab-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista de registros puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-golimumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (100 interacciones registradas; se listan ejemplos):
  - **Mayor**: corticosteroides sistémicos y oftálmicos (hidrocortisona, prednisona, prednisolona, dexametasona, betametasona, budesonida, triamcinolona), deferiprona, y radiofármacos/anticuerpos radiomarcados (iobenguano I-131, ibritumomab tiuxetán, tositumomab).
  - **Moderada**: metronidazol, tinidazol, rosuvastatina, simvastatina.
  - **Menor**: sales de zinc (sulfato, acetato, gluconato).

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el puntaje del modelo (0,9967), sin ensayos clínicos, literatura ni un mecanismo plausible mediado por TNF para una condición mecánica del coxis. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis biológica que vincule el TNF con la hipermovilidad del coxis
- Búsqueda de estudios preclínicos o clínicos que aborden directamente esta condición
- Información de seguridad del prospecto (advertencias y contraindicaciones)
- Evaluación de la compatibilidad de vía de administración y de la similitud con el uso original

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Simponi (golimumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f86cb4a7-c358-4136-ae57-b32bda9bba00) |
| 2026-11-24 | Eliminado: "La lista de registros puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

