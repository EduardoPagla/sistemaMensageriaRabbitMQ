import pika
import json
from config import RABBIT_CONFIG

LOGIN_QUEUE = 'login_queue'

def callback_login(ch, method, properties, body):
    try:
        message_data = json.loads(body.decode())
        user = message_data.get('user', 'Usuário Desconhecido')
        print(f"[LOGIN] {user} acabou de fazer login!")
        
    except json.JSONDecodeError:
        print(f"[LOGIN] Erro ao decodificar JSON: {body.decode()}")

try:
    params = pika.URLParameters(RABBIT_CONFIG)
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.queue_declare(queue=LOGIN_QUEUE) 
    channel.basic_consume(
        queue=LOGIN_QUEUE, 
        on_message_callback=callback_login, 
        auto_ack=True 
    )

    print(f'Cliente Login aguardando mensagens na fila: {LOGIN_QUEUE}...')
    channel.start_consuming()

except KeyboardInterrupt:
    print("\n[CLIENTE LOGIN] Parando...")
    if connection.is_open:
        connection.close()
except pika.exceptions.AMQPConnectionError as e:
    print(f"ERRO: Verifique o Docker. {e}")