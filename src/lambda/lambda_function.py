import json
import logging
import os
from datetime import datetime, timezone

import boto3
from botocore.exceptions import ClientError

# Configuración del logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Variables de entorno (las configuramos después)
SES_REGION = os.environ.get("SES_REGION", "us-east-1")
SENDER     = os.environ["SENDER_EMAIL"]
RECIPIENT  = os.environ["RECIPIENT_EMAIL"]
SUBJECT    = "Alerta de Emergencia"

# Cliente de SES
ses = boto3.client("ses", region_name=SES_REGION)


def enviar_correo(placa, estado):
    """Envía un correo de alerta de emergencia usando SES."""

    cuerpo_texto = (
        f"🚨 Alerta de Emergencia\n\n"
        f"Placa: {placa}\n"
        f"Estado: {estado}\n"
        f"Evento: Emergency\n"
        f"Fecha/Hora: {datetime.now(timezone.utc).isoformat()}\n"
    )

    cuerpo_html = (
        f"<html><body>"
        f"<h2>🚨 Alerta de Emergencia</h2>"
        f"<p><b>Placa:</b> {placa}</p>"
        f"<p><b>Estado:</b> {estado}</p>"
        f"<p><b>Evento:</b> Emergency</p>"
        f"<p><b>Fecha/Hora:</b> {datetime.now(timezone.utc).isoformat()}</p>"
        f"</body></html>"
    )

    respuesta = ses.send_email(
        Source=SENDER,
        Destination={"ToAddresses": [RECIPIENT]},
        Message={
            "Subject": {"Data": SUBJECT, "Charset": "UTF-8"},
            "Body": {
                "Text": {"Data": cuerpo_texto, "Charset": "UTF-8"},
                "Html": {"Data": cuerpo_html, "Charset": "UTF-8"},
            },
        },
    )
    return respuesta["MessageId"]


def lambda_handler(event, context):
    """
    Punto de entrada de la Lambda.
    Recibe eventos de SQS, detecta emergencias y envía correos.
    """
    failures = []

    for record in event.get("Records", []):
        msg_id = record["messageId"]
        try:
            # Parsear el JSON del mensaje
            payload = json.loads(record["body"])
            tipo    = payload.get("type")
            placa   = payload.get("vehicle_plate", "N/A")
            estado  = payload.get("status", "N/A")

            ahora = datetime.now(timezone.utc).isoformat()

            if tipo == "Emergency":
                # LOG: Recepción del evento de emergencia
                logger.info(json.dumps({
                    "event": "emergency_received",
                    "timestamp": ahora,
                    "vehicle_plate": placa,
                    "status": estado,
                    "sqs_message_id": msg_id,
                }))

                # Enviar correo
                ses_message_id = enviar_correo(placa, estado)

                # LOG: Envío exitoso del correo
                logger.info(json.dumps({
                    "event": "email_sent",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "ses_message_id": ses_message_id,
                    "vehicle_plate": placa,
                    "recipient": RECIPIENT,
                }))

            else:
                # Evento de posición (no requiere correo)
                logger.info(json.dumps({
                    "event": "position_received",
                    "timestamp": ahora,
                    "vehicle_plate": placa,
                }))

        except ClientError as e:
            logger.error(json.dumps({
                "event": "ses_error",
                "error": str(e),
                "sqs_message_id": msg_id,
            }))
            failures.append({"itemIdentifier": msg_id})

        except Exception as e:
            logger.error(json.dumps({
                "event": "processing_error",
                "error": str(e),
                "sqs_message_id": msg_id,
            }))
            failures.append({"itemIdentifier": msg_id})

    # Retornar los que fallaron para que SQS los reintente
    return {"batchItemFailures": failures}
