# Consolidación nocturna de ventas para cooperativa

Origen: **gemini** · Nube: Google Cloud

### Consolidación nocturna de ventas para cooperativa
Estimado estudiante, en este proyecto diseñaremos una arquitectura en Google Cloud para consolidar archivos CSV cada noche. Usaremos un enfoque sin servidor y de bajo costo que almacena los archivos en la nube, procesa la información y la dispone para consultas SQL mediante un tablero de indicadores.

**Decisiones de diseño**
- **Usar funciones sin servidor en lugar de máquinas virtuales.** en lugar de Mantener una máquina virtual encendida 24/7.: Cloud Functions solo cobra por el tiempo exacto de ejecución nocturna, lo que reduce drásticamente el costo para procesamiento por lotes.
- **Utilizar BigQuery para las consultas SQL.** en lugar de Instalar una base de datos relacional tradicional en un servidor.: BigQuery es un servicio gestionado ideal para consultas analíticas sin necesidad de administrar infraestructura ni discos.

**Riesgos**
- Un formato incorrecto en los archivos CSV podría detener el proceso de consolidación nocturna.
- Límites de cuota gratuitos o superación de presupuesto si el volumen de datos crece inesperadamente.

**Para empezar**
1. Crear un depósito en Cloud Storage para almacenar los archivos CSV.
2. Configurar el conjunto de datos y las tablas en BigQuery.
3. Desplegar el código de la función en Cloud Functions para procesar los datos.
4. Configurar las alertas en Cloud Logging para notificar fallos en las cargas.

_La app revisó la propuesta y no tuvo que corregir nada._

## Equivalencias multinube
| Componente | Categoría | Google Cloud | AWS | Azure |
|---|---|---|---|---|
| Cloud Storage | Almacenamiento de objetos | Cloud Storage | Amazon S3 | Azure Blob Storage |
| Cloud Functions | Funciones sin servidor | Cloud Run functions | AWS Lambda | Azure Functions |
| BigQuery | Almacén de datos analítico | BigQuery | Amazon Redshift | Microsoft Fabric Data Warehouse |
| Cloud Logging | Registros (logs) | Cloud Logging | Amazon CloudWatch Logs | Azure Monitor Logs |
| IAM | Gestión de identidades y accesos | Identity and Access Management (IAM) | AWS IAM | Microsoft Entra ID y Azure RBAC |

## Revisión de presencia
|  | Pilar | Buena práctica | Qué agregar |
|---|---|---|---|
| Falta | Seguridad | Las claves están fuera del código | Agregar un gestor de secretos para las claves y contraseñas. |
| Presente | Seguridad | Hay permisos por persona y por servicio |  |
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
| BigQuery | BigQuery | Por datos procesados en las consultas (o capacidad reservada) y GB guardado |
| Cloud Logging | Cloud Logging | Por GB de registros guardados, con capa gratuita |
| IAM | Identity and Access Management (IAM) | Sin costo |

No es una cotización. Confirme precios y disponibilidad en las fuentes oficiales.

## Diagrama editable
```mermaid
flowchart LR
  n0["Puntos de atención · Externo"]
  n1["Cloud Storage · Cloud Storage"]
  n2["Cloud Functions · Cloud Run functions"]
  n3["BigQuery · BigQuery"]
  n4["Cloud Logging · Cloud Logging"]
  n5["IAM · Identity and Access Management (IAM)"]
  n0 -->|"Sube los archivos CSV diarios"| n1
  n1 -->|"Dispara la función al recibir "| n2
  n2 -->|"Inserta los datos consolidados"| n3
  n2 -->|"Reporta errores de ejecución"| n4
```
