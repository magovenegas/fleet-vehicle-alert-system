# 🚨 Sistema de Alerta Temprana para Flota Vehicular en AWS

![Badge](https://img.shields.io/badge/AWS-Serverless-FF9900?style=for-the-badge&logo=amazon-aws)
![Badge](https://img.shields.io/badge/Python-3.12-3776ab?style=for-the-badge&logo=python)
![Badge](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

Un sistema serverless que recibe y procesa eventos de vehículos en tiempo real,
detecta emergencias y envía alertas por correo automáticamente.

**Procesa 1000 eventos en 30 segundos con máximo 10 instancias Lambda.**

## 📊 Características

- ✅ API REST con rate limiting (15 rps)
- ✅ Cola SQS como buffer de mensajes
- ✅ Lambda sin servidor (concurrencia controlada)
- ✅ Notificaciones por email (SES)
- ✅ Logging estructurado (CloudWatch)
- ✅ 100% de peticiones procesadas
- ✅ Entrega de correos en < 15 segundos

## 🏗️ Arquitectura
[k6 - 1000 requests/30s]
↓
[API Gateway REST - Rate: 15 rps]
↓
[Amazon SQS - Buffer]
↓
[Lambda - Max 10 instancias]
↓
[Amazon SES] → Gmail

Ver [arquitectura.md](./docs/arquitectura.md) para más detalles.

## 🚀 Requisitos Previos

- Cuenta de AWS
- Python 3.12+
- k6 instalado (`brew install k6` o https://k6.io/docs/getting-started/installation/)
- Git

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-username/fleet-vehicle-alert-system.git
cd fleet-vehicle-alert-system
```

### 2. Configurar AWS

- Crear cola SQS: `fleet-events-queue`
- Crear función Lambda: `fleet-emergency-processor`
- Configurar SES con emails verificados
- Crear API Gateway REST con integración a SQS

Ver [guia-implementacion.md](./docs/guia-implementacion.md) para pasos detallados.

### 3. Configurar variables de entorno (Lambda)

En AWS Lambda, agregar:

SENDER_EMAIL=tu-email@gmail.com
RECIPIENT_EMAIL=tu-email@gmail.com
SES_REGION=us-east-1

### 4. Ejecutar pruebas con k6

```bash
cd k6

# Test con 10% de emergencias
k6 run -e API_URL=https://TU-API-ID.execute-api.us-east-1.amazonaws.com/prod/events k6-script.js

# Test con solo la última petición como emergencia
k6 run -e API_URL=https://TU-API-ID.execute-api.us-east-1.amazonaws.com/prod/events k6-script-ultima-emergency.js
```

## 📊 Resultados Esperados

✓ Peticiones exitosas: 1000/1000 (100%)
✓ Tasa de fallo: 0%
✓ Duración p95: < 1000ms
✓ Correos recibidos: ~100 (10% de 1000)
✓ Latencia email: 2-8 segundos

## 📁 Estructura del Proyecto

.
├── README.md
├── .gitignore
├── src/
│   └── lambda/
│       └── lambda_function.py          # Código principal
├── k6/
│   ├── k6-script.js                    # Test con 10% emergencias
│   └── k6-script-ultima-emergency.js   # Test solo última emergencia
├── docs/
│   ├── arquitectura.md                 # Diagrama y flujo
│   └── guia-implementacion.md          # Pasos detallados
└── screenshots/
└── (evidencia del proyecto)

## 🔒 Seguridad

- ✅ No hay credenciales en el código
- ✅ Variables de entorno para datos sensibles
- ✅ Account ID no expuesto
- ✅ Claves de acceso AWS no incluidas

## 📈 Métricas Logradas

| Métrica | Valor |
|---------|-------|
| Solicitudes/segundo (pico) | 33 rps |
| Rate limit API Gateway | 15 rps |
| Instancias Lambda máximas | 10 |
| Tiempo de entrega de correo | 2-8 seg |
| Disponibilidad | 100% |
| Tasa de éxito | 100% |

## 💡 Aprendizajes

1. **Integración directa API Gateway → SQS** (sin Lambda intermedia)
2. **Desacoplamiento con colas** para manejar picos de carga
3. **Concurrencia reservada** en Lambda para control de recursos
4. **Rate limiting** a nivel de API Gateway
5. **Logging estructurado en JSON** para observabilidad
6. **Event-driven architecture** con serverless

## 📚 Documentación

- [Guía de implementación paso a paso](./docs/guia-implementacion.md)
- [Diagrama de arquitectura](./docs/arquitectura.md)
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/)
- [API Gateway Service Integration with SQS](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-logging.html)

## 📞 Contacto

- GitHub: [@tu-username](https://github.com/tu-username)
- LinkedIn: [Tu perfil]

## 📄 Licencia

MIT License - siéntete libre de usar y modificar este proyecto.

---

**Nota:** Este es un proyecto académico para aprender arquitectura serverless en AWS.
Reemplaza los placeholders con tus propios valores antes de ejecutar.
