import sqlite3


def upgrade_audit_db():
    conn = sqlite3.connect('cloud_inventory.db')
    cursor = conn.cursor()

    # Tabla de activos (ya la tenías, pero asegúrate de que esté)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS assets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resource_type TEXT NOT NULL,
            resource_name TEXT NOT NULL,
            public_access BOOLEAN,
            mfa_enabled BOOLEAN,
            encryption_enabled BOOLEAN -- Nueva columna para mayor complejidad
        )
    ''')

    # NUEVA TABLA: Historial de resultados
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            total_vulnerabilidades INTEGER,
            nivel_riesgo_promedio TEXT
        )
    ''')

    conn.commit()
    conn.close()
    print("🚀 Base de datos evolucionada con tablas de historial.")


if __name__ == "__main__":
    upgrade_audit_db()
