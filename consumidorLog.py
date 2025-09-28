# consumidor_log.py
import pika
import json
from config import RABBIT_CONFIG

LOG_QUEUE = 'log_queue'

def callback_log(ch, method, properties, body):
    try:
        message_data = json.loads(body.decode())
        user = message_data.get('user', 'Usuário Desconhecido')
        event = message_data.get('event', 'Evento Desconhecido')
        print(f"[LOG] {user} executou o evento: {event}")
        
    except json.JSONDecodeError:
        print(f"[LOG] Erro ao decodificar JSON: {body.decode()}")

try:
    params = pika.URLParameters(RABBIT_CONFIG)
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.queue_declare(queue=LOG_QUEUE) 
    channel.basic_consume(
        queue=LOG_QUEUE, 
        on_message_callback=callback_log, 
        auto_ack=True 
    )

    print(f'Cliente Log aguardando mensagens na fila: {LOG_QUEUE}...')
    channel.start_consuming()

except KeyboardInterrupt:
    print("\n[CLIENTE LOG] Parando...")
    if connection.is_open:
        connection.close()
except pika.exceptions.AMQPConnectionError as e:
    print(f"ERRO: Verifique o Docker. {e}")