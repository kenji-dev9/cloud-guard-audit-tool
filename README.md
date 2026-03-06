# 🛡️ CloudGuard Local: Auditoría de Seguridad Cloud

Herramienta de auditoría estática desarrollada por **Matías Urrutia** (@kenji-dev9). Este proyecto simula un motor de cumplimiento (compliance) para activos de infraestructura en la nube, detectando fallos de configuración críticos.

## 🚀 Características
* **Inventario de Activos:** Gestión estructurada mediante SQL.
* **Motor de Escaneo:** Detección automatizada de vulnerabilidades basada en severidad.
* **Persistencia:** Historial de escaneos para trazabilidad de seguridad.
* **Security by Design:** Uso de consultas parametrizadas para evitar ataques de Inyección SQL.

## 🛠️ Stack Tecnológico
* **Lenguaje:** Python 3.x
* **Base de Datos:** SQLite 3
* **Control de Versiones:** Git & GitHub

## 📋 Estándares de Seguridad Aplicados
El motor busca activamente desviaciones de las mejores prácticas de la industria:
1. **Acceso Público:** Detección de Buckets S3 abiertos (Riesgo de Filtración).
2. **MFA Enforcement:** Identificación de usuarios IAM sin autenticación multifactor.
3. **Cifrado:** Validación de cifrado en reposo para recursos críticos.

---
*Proyecto desarrollado con enfoque en Ciberseguridad y Arquitectura Cloud.*