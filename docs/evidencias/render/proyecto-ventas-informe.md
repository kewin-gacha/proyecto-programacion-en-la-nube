# Arquitectura de procesamiento nocturno de ventas para cooperativa

Origen: **gemini** · Nube: Google Cloud

### Arquitectura de procesamiento nocturno de ventas para cooperativa
Estimado estudiante, diseñamos una arquitectura simple y de muy bajo costo en Google Cloud para consolidar archivos CSV cada noche. Usamos servicios sin servidor y almacenamiento gestionado para cumplir con sus requisitos sin gastar de más.

**Decisiones de diseño**
- **Usar Cloud Functions en lugar de Kubernetes gestionado para procesar los lotes.** en lugar de Implementar un clúster de Kubernetes gestionado con Google Kubernetes Engine.: Cloud Functions no tiene costos de mantenimiento por infraestructura fija, lo cual es ideal para cargas que solo ocurren una vez al día.
- **Utilizar Cloud SQL con la edición de menor tamaño.** en lugar de Usar un almacén de datos analítico como BigQuery.: Para un volumen moderado de analistas y datos agregados diarios, Cloud SQL ofrece menor costo base y soporte completo para SQL estándar.

**Riesgos**
- Un formato incorrecto en los archivos CSV de los puntos de venta puede causar errores en la función nocturna.
- Si la base de datos se mantiene encendida 24/7 en su tamaño mínimo, generará un costo base fijo que debe evaluarse frente al presupuesto.

**Para empezar**
1. Crear un depósito de Cloud Storage para almacenar los archivos CSV originales y los respaldos.
2. Configurar una instancia de Cloud SQL con la base de datos relacional y definir los permisos por usuario.
3. Desplegar la función en Cloud Functions conectándola al almacenamiento y a la base de datos.
4. Configurar Cloud Monitoring para recibir avisos en caso de que falle la ejecución nocturna.

_La app revisó la propuesta y no tuvo que corregir nada._

## Equivalencias multinube
| Componente | Categoría | Google Cloud | AWS | Azure |
|---|---|---|---|---|
| Cloud Storage | Almacenamiento de objetos | Cloud Storage | Amazon S3 | Azure Blob Storage |
| Cloud Functions | Funciones sin servidor | Cloud Run functions | AWS Lambda | Azure Functions |
| Cloud SQL | Base de datos relacional | Cloud SQL | Amazon RDS | Azure SQL Database |
| Cloud Monitoring | Monitoreo y métricas | Cloud Monitoring | Amazon CloudWatch | Azure Monitor |
| Secret Manager | Gestión de secretos | Secret Manager | AWS Secrets Manager | Azure Key Vault |

## Revisión de presencia
|  | Pilar | Buena práctica | Qué agregar |
|---|---|---|---|
| Presente | Seguridad | Las claves están fuera del código |  |
| Falta | Seguridad | Hay permisos por persona y por servicio | Definir con IAM quién puede hacer qué, con el menor permiso posible. |
| Falta | Seguridad | Lo interno va por una red privada | Ubicar bases de datos y servicios internos en una red privada (VPC). |
| Presente | Confiabilidad | El cómputo escala o se recupera solo |  |
| Presente | Confiabilidad | Los datos están en un servicio gestionado |  |
| Presente | Excelencia operativa | Se puede vigilar qué pasa |  |
| Falta | Excelencia operativa | El despliegue es automático y repetible | Automatizar el despliegue con CI/CD o describir la infraestructura como código. |
| Falta | Costo | El gasto está vigilado | Crear un presupuesto con alertas para no llevarse sorpresas en la factura. |

**Limitación:** no se comprueban configuraciones, IAM, backups ni tolerancia real a fallos.

## Cómo cobra
| Componente | Servicio en Google Cloud | Cómo cobra |
|---|---|---|
| Cloud Storage | Cloud Storage | Por GB guardado al mes, operaciones y datos que salen a internet |
| Cloud Functions | Cloud Run functions | Por número de invocaciones y tiempo de ejecución |
| Cloud SQL | Cloud SQL | Por instancia encendida y almacenamiento |
| Cloud Monitoring | Cloud Monitoring | Capa gratuita y luego por volumen de métricas |
| Secret Manager | Secret Manager | Por secretos guardados y accesos |

No es una cotización. Confirme precios y disponibilidad en las fuentes oficiales.

## Diagrama editable
```mermaid
flowchart LR
  n0["Puntos de venta · Externo"]
  n1["Cloud Storage · Cloud Storage"]
  n2["Cloud Functions · Cloud Run functions"]
  n3["Cloud SQL · Cloud SQL"]
  n4["Analistas · Externo"]
  n5["Cloud Monitoring · Cloud Monitoring"]
  n6["Secret Manager · Secret Manager"]
  n0 -->|"Sube archivos CSV"| n1
  n1 -->|"Activa la función al subir arc"| n2
  n6 -->|"Provee credenciales de base de"| n2
  n2 -->|"Inserta datos agregados"| n3
  n4 -->|"Consulta indicadores por SQL"| n3
  n2 -->|"Envía alertas de error si fall"| n5
```
