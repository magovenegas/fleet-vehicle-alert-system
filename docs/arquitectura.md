# Arquitectura del Sistema

## Componentes
[k6 Load Test]
↓ 1000 requests en 30s
[API Gateway REST]
↓ Rate Limit: 15 rps
[Amazon SQS]
↓ Buffer de mensajes
[AWS Lambda]
↓ Procesa emergencias
[Amazon SES]
↓ Envía correos
[Gmail]

## Flujo de datos

1. **k6 envía 1000 peticiones POST** con payloads de vehículos
2. **API Gateway recibe** y aplica throttling (15 rps)
3. **SQS almacena** los mensajes en buffer
4. **Lambda procesa** con máximo 10 instancias concurrentes
5. **Si tipo == "Emergency"**, Lambda envía correo vía SES
6. **Gmail recibe** la alerta en menos de 15 segundos

## Requisitos no funcionales

- Rate limit: 15 peticiones/segundo
- Máximo 10 instancias Lambda simultáneas
- 100% de eventos procesados
- Correo en menos de 15 segundos

## Tecnologías

- **API Gateway:** Recibe requests HTTP, integración directa a SQS
- **SQS:** Cola estándar con DLQ, visibility timeout 180s
- **Lambda:** Runtime Python 3.12, reserved concurrency 10
- **SES:** Envío de correos en sandbox (emails verificados)
- **CloudWatch:** Logging estructurado en JSON
- **k6:** Load testing con constant-arrival-rate