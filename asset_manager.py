import sqlite3


def register_asset(r_type, r_name, public, mfa):
    conn = sqlite3.connect('cloud_inventory.db')
    cursor = conn.cursor()

    query = 'INSERT INTO assets (resource_type, resource_name, public_access, mfa_enabled) VALUES (?, ?, ?, ?)'
    cursor.execute(query, (r_type, r_name, public, mfa))

    conn.commit()
    conn.close()
    print(f"📦 Recurso '{r_name}' registrado.")


if __name__ == "__main__":
    # Registremos un par de ejemplos para probar
    register_asset('S3', 'bucket-datos-clientes',
                   True, False)  # Alerta: Es público
    register_asset('IAM', 'admin-matias', False,
                   False)        # Alerta: Sin MFA
