import sqlite3


def run_scan():
    conn = sqlite3.connect('cloud_inventory.db')
    cursor = conn.cursor()

    print("\n🔍 --- INICIANDO ESCANEO DE SEGURIDAD ---")

    # Buscar Buckets públicos (Riesgo de filtración)
    cursor.execute(
        "SELECT resource_name FROM assets WHERE resource_type = 'S3' AND public_access = 1")
    for row in cursor.fetchall():
        print(
            f"⚠️ RIESGO: El Bucket '{row[0]}' es PÚBLICO. Cerrar acceso de inmediato.")

    # Buscar Usuarios sin MFA
    cursor.execute(
        "SELECT resource_name FROM assets WHERE resource_type = 'IAM' AND mfa_enabled = 0")
    for row in cursor.fetchall():
        print(f"🚨 ALERTA: El usuario '{row[0]}' no tiene MFA activo.")

    conn.close()


if __name__ == "__main__":
    run_scan()
