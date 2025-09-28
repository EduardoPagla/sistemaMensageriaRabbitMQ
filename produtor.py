# produtor.py
import pika
import json
import time
from datetime import datetime
from config import RABBIT_CONFIG

EXCHANGE_NAME = 'user_events'
LOGIN_QUEUE = 'login_queue'
LOG_QUEUE = 'log_queue'

try:
    params = pika.URLParameters(RABBIT_CONFIG)
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.exchange_declare(exchange=EXCHANGE_NAME, exchange_type='direct')
    channel.queue_declare(queue=LOGIN_QUEUE)
    channel.queue_declare(queue=LOG_QUEUE)
    channel.queue_bind(exchange=EXCHANGE_NAME, queue=LOGIN_QUEUE, routing_key='user.login')
    channel.queue_bind(exchange=EXCHANGE_NAME, queue=LOG_QUEUE, routing_key='user.login')
    channel.queue_bind(exchange=EXCHANGE_NAME, queue=LOG_QUEUE, routing_key='user.upload')
    channel.queue_bind(exchange=EXCHANGE_NAME, queue=LOG_QUEUE, routing_key='user.logout')

    events_to_send = [
        {'user': 'Eduardo', 'event': 'user.login'},    
        {'user': 'Maria', 'event': 'user.upload'},  
        {'user': 'João', 'event': 'user.logout'},   
        {'user': 'Pedro', 'event': 'user.login'},   
    ]

    print(f"Produtor enviando eventos para a exchange: {EXCHANGE_NAME}...")
    
    for event_data in events_to_send:
        message = {
            "user": event_data['user'],
            "event": event_data['event'],
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
        
        json_message = json.dumps(message)
        routing_key = event_data['event']
        channel.basic_publish(
            exchange=EXCHANGE_NAME, 
            routing_key=routing_key, 
            body=json_message.encode('utf-8')
        )
        
        print(f" -> Enviado: {routing_key:<11} | Usuário: {event_data['user']}")
        time.sleep(0.5)

    print("\nEnvio de eventos concluído. Fechando conexão.")
    connection.close()

except pika.exceptions.AMQPConnectionError as e:
    print(f"ERRO: Verifique o Docker. {e}")
except KeyboardInterrupt:
    print(f"\n[PRODUTOR] Interrompido.")
    if connection.is_open:
        connection.close()