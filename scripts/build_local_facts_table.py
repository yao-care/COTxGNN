#!/usr/bin/env python3
"""藥物頁「## Resumen de Hechos del Registro Sanitario en Colombia」（程式產生的在地事實表）的薄殼（COTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/co_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 tfda.records 數出來的分布）。

本站放哪些欄（2026-12-25 逐欄量測證據包 10,245 筆紀錄的「非空筆數／相異值數／每頁相異值中位數」，只放兩者都夠大的）：
  dosage_form     Forma farmacéutica（INVIMA 原文，86 種寫法；每頁中位數 2 種）
  license_holder  Titular del registro（829 家，每頁中位數 4 家）＝哥倫比亞的持證商名稱，別站不會相同
  indication      Descripción ATC（INVIMA 這一欄放的是 ATC 描述，就是成分或複方組合，978 種；本站許可證表的第四欄也是這個欄）
沒有放的欄：manufacturer（10,245 筆全部與 license_holder 逐字相同，重複）、status（只數現行有效，所以 99.8% 的頁只會是「Vigente」一列，沒有分布可言）、
  brand_name_en／ingredients（成分含量的長句，每筆幾乎都不同，沒有分布可言）、approval_date（日期，不是分類）。

「現行有效」的判定沿用本站 scripts/sync_license_tables.py 的 cls()（license_status 優先，沒有就看 INVIMA 的 status 原文），
不是共用程式預設的 license_status=="valid"——本站證據包只有 1,864／10,245 筆有 license_status。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

_s = importlib.util.spec_from_file_location("co_slt", ROOT / "scripts" / "sync_license_tables.py")
_SLT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_SLT)


def is_valid(r):
    """現行有效＝本站許可證表同一條規則（scripts/sync_license_tables.py cls）"""
    return _SLT.cls(r) == "valid"



JUNK = {"nan", "none", "null", "n/a", "na", "-", "--"}


def prep(records):
    """證據包裡 pandas 轉出來的佔位字串（"nan" 等）當成空值，不要變成表上的一列（2026-12-25 量測：本站 0 筆，加上去是為了跟其他站同一條規則）"""
    out = []
    for r in records or []:
        bad = [k for k, v in r.items() if isinstance(v, str) and v.strip().lower() in JUNK]
        out.append({k: ("" if k in bad else v) for k, v in r.items()} if bad else r)
    return out

HEADING = "## Resumen de Hechos del Registro Sanitario en Colombia"
BEFORE = [r"^## Consideraciones de Seguridad\b", r"^## Conclusión y Próximos Pasos\b",
          r"^## Descargo de responsabilidad\b"]
FIELDS = [("dosage_form", "Forma farmacéutica", 8),
          ("license_holder", "Titular del registro", 6),
          ("indication", "Descripción ATC", 4)]

TEXT = {
    "country": "Colombia",
    "cols": ["Categoría", "Valor (texto original del INVIMA)", "Registros vigentes"],
    "lead": ("Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este "
             "informe. Para {drug} los datos contienen {total} registro(s): {valid} vigente(s) y {cancelled} "
             "cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna "
             "«Valor» se copian del texto original del INVIMA, sin traducir."),
    "other": "otros {n} valor(es)",
    "names": {},
    "tail": ("Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre "
             "{valid} registro(s) vigente(s) en {country}. El programa recalcula la tabla cada vez que cambian "
             "los datos de registro. Consultado el {accessed}"),
    "summary": "Resumen de hechos del registro sanitario en {country} (recuento sobre {valid} registro(s) vigente(s))",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（劑型、持證商、ATC 描述的分布，只數現行有效的登記），不需要新來源。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("Las cifras se cuentan a partir de los datos de registro sanitario usados en este informe y el "
             "programa las recalcula cada vez que esos datos cambian."),
    "source": {"title": "INVIMA — Consulta de Registros Sanitarios (CUM)",
               "url": "https://www.invima.gov.co/consultas-registros-y-documentos-asociados"},
}

CFG = L.Cfg(ROOT, "co", HEADING, BEFORE, TEXT, FIELDS)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
