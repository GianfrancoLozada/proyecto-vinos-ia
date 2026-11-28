"""
crear_base_datos.py
-------------------
Crea la base de datos SQLite database/vinos.db ejecutando, en orden:
    1. database/01_schema.sql   (estructura: tablas, índice y vista)
    2. database/02_inserts.sql  (datos de las entidades cultivar y muestra)
y luego valida el resultado.

Uso:
    python scripts/crear_base_datos.py
"""
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DB = RAIZ / "database" / "vinos.db"
SCRIPTS_SQL = [RAIZ / "database" / "01_schema.sql",
               RAIZ / "database" / "02_inserts.sql"]


def main() -> None:
    if DB.exists():
        DB.unlink()                                   # base limpia
    with sqlite3.connect(DB) as con:
        con.execute("PRAGMA foreign_keys = ON;")
        for archivo in SCRIPTS_SQL:
            con.executescript(archivo.read_text(encoding="utf-8"))
            print(f"Ejecutado: {archivo.name}")

        # Validaciones
        for tabla in ("cultivar", "muestra"):
            n = con.execute(f"SELECT COUNT(*) FROM {tabla}").fetchone()[0]
            print(f"  {tabla:<9}: {n} registros")
        huerfanas = con.execute(
            "SELECT COUNT(*) FROM muestra m LEFT JOIN cultivar c "
            "ON c.cultivar_id = m.cultivar_id WHERE c.cultivar_id IS NULL"
        ).fetchone()[0]
        print(f"  muestras sin cultivar: {huerfanas}")
    print(f"Base de datos creada en {DB.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
