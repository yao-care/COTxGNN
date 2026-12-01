---
layout: default
title: Doxylamine
parent: Solo Predicción del Modelo (L5)
nav_order: 236
evidence_level: L5
indication_count: 1
monitor_inn: "Doxylamine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-11-24
description: "Doxylamine: nueva indicación predicha, enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). Indicación original: DOXILAMINA. COMBINACIONES"
---

# Doxylamine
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

## Doxilamina: antihistamínico H1 con efecto anticolinérgico → enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Doxilamina es un antihistamínico H1 de primera generación con acción anticolinérgica.
El modelo TxGNN predice que podría ser útil para **enfermedad de la cavidad nasal (nasal cavity disease)**, pero actualmente no hay ensayos clínicos ni publicaciones que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | DOXILAMINA. COMBINACIONES |
| Nueva Indicación Predicha | enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0,9936 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Doxylamine es (traducción no oficial): «Antagonista del receptor H1 de histamina». Texto original en inglés: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, la doxilamina bloquea los receptores de histamina H1 y tiene efectos anticolinérgicos que reducen las secreciones.

Mecanísticamente, el bloqueo H1 y el efecto secante anticolinérgico podrían disminuir la rinorrea y la congestión nasal en cuadros de rinitis mediados por histamina. Sin embargo, "enfermedad de la cavidad nasal" es una categoría amplia e inespecífica, por lo que el vínculo mecanístico no puede asociarse a una patología definida. La compatibilidad de vía de administración y la similitud con la indicación original aún no han sido evaluadas.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20069694 | PLURIAMIN® TABLETAS DE LIBERACIÓN RETARDADA | TABLETA DE LIBERACION RETARDADA | DOXILAMINA. COMBINACIONES | Vigente |
| 20071791 | PLENIV® | CÁPSULA BLANDA DE GELATINA CON CUBIERTA ENTÉRICA | DOXILAMINA. COMBINACIONES | Vigente |
| 20205655 | BONJESTA® XR 20MG | TABLETA DE LIBERACION PROLONGADA | DOXILAMINA. COMBINACIONES | Vigente |
| 20218557 | TABCIN® EXTRA FUERTE NOCHE | CAPSULA BLANDA | PARACETAMOL | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-doxylamine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista de registros puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-doxylamine-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (100 interacciones registradas; se listan las principales):
  - **Mayores**: cloruro de potasio y citrato de potasio.
  - **Moderadas**: hiosciamina, atropina, escopolamina, glicopirronio, clidinio, diciclomina, propantelina, metscopolamina y mepenzolato (efectos anticolinérgicos aditivos); morfina, opio, loperamida y eluxadolina (opioides y fármacos de acción intestinal); dronabinol y nabilona; metoclopramida.
- **Condiciones de precaución registradas en las bases de datos de relaciones fármaco-enfermedad** (no provienen del texto del prospecto): hipertensión, enfermedad hepática e insuficiencia hepática, pancreatitis, enfermedad de la vesícula biliar, úlcera péptica, diabetes y cetoacidosis diabética, hiperplasia prostática benigna, obstrucción del cuello vesical, glaucoma de ángulo cerrado, hipertensión ocular, enfermedad coronaria e infarto de miocardio, aterosclerosis, taquicardia ventricular, hipertiroidismo, abuso de sustancias, hemoglobinopatías e intoxicación por paracetamol.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos ni literatura que estudien directamente esta enfermedad, y la categoría predicha es demasiado amplia para definir una hipótesis terapéutica concreta.

**Para avanzar se necesita:**
- Definir una indicación nasal específica (por ejemplo, rinitis alérgica o rinorrea) y revisar la literatura existente.
- Datos detallados del mecanismo de acción.
- Evaluar la compatibilidad de la vía de administración y la formulación para uso nasal.
- Obtener advertencias y contraindicaciones del prospecto en INVIMA para la revisión de seguridad.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392) |
| 2026-11-24 | Eliminado: "La lista de registros puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

