import sqlite3


def init_audit_db():
    conn = sqlite3.connect('cloud_inventory.db')
    cursor = conn.cursor()

    # Tabla de activos de infraestructura
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS assets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resource_type TEXT NOT NULL, -- Ej: S3, EC2, IAM
            resource_name TEXT NOT NULL,
            public_access BOOLEAN,      -- Seguridad: ¿Es público?
            mfa_enabled BOOLEAN         -- Seguridad: ¿Tiene MFA?
        )
    ''')

    conn.commit()
    conn.close()
    print("✅ Base de datos de auditoría inicializada.")


if __name__ == "__main__":
    init_audit_db()
