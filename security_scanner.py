import sqlite3


def run_advanced_scan():
    conn = sqlite3.connect('cloud_inventory.db')
    cursor = conn.cursor()
    vulnerabilidades = 0

    print("\n🛡️ --- INICIANDO AUDITORÍA TÉCNICA DE SEGURIDAD ---")

    # 1. Búsqueda de Riesgos Críticos (S3 Público)
    cursor.execute(
        "SELECT resource_name FROM assets WHERE resource_type = 'S3' AND public_access = 1")
    for row in cursor.fetchall():
        print(
            f"[CRÍTICO] 🔴 Data Leak: El Bucket '{row[0]}' permite lectura pública.")
        vulnerabilidades += 1

    # 2. Búsqueda de Riesgos Altos (IAM sin MFA)
    cursor.execute(
        "SELECT resource_name FROM assets WHERE resource_type = 'IAM' AND mfa_enabled = 0")
    for row in cursor.fetchall():
        print(
            f"[ALTO]    🟠 Identidad: Usuario '{row[0]}' vulnerable a robo de credenciales (Sin MFA).")
        vulnerabilidades += 1

    # Guardar resultado en el historial
    riesgo_final = "BAJO" if vulnerabilidades == 0 else "ALTO" if vulnerabilidades > 2 else "MEDIO"
    cursor.execute("INSERT INTO scan_history (total_vulnerabilidades, nivel_riesgo_promedio) VALUES (?, ?)",
                   (vulnerabilidades, riesgo_final))

    conn.commit()
    conn.close()
    print(f"\n✅ Auditoría finalizada. Hallazgos totales: {vulnerabilidades}")


if __name__ == "__main__":
    run_advanced_scan()
