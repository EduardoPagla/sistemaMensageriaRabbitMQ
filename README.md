# Sistema de Notificações Assíncronas com RabbitMQ

### Disciplina: Computação Distribuída
### Professor: Luciano Camargo Cruz
### Aluno: Eduardo Pagliarini Herter

---

## 💻 Descrição da Atividade

Este projeto foi desenvolvido como parte de uma atividade avaliativa para demonstrar a aplicação de um **Message Broker** (Corretor de Mensagens) em um sistema de notificações assíncronas. O objetivo é simular o roteamento de diferentes ações de usuários (login, upload e logout) para filas específicas, utilizando o RabbitMQ como central de distribuição.

O trabalho foi desenvolvido com a biblioteca 'pika' em Python.

## ⚙️ Arquitetura e Desenvolvimento

A solução implementa uma topologia de mensageria que permite o roteamento seletivo e o consumo paralelo de eventos:

### 1. Exchange do Tipo 'Direct'

* **Nome:** 'user_events'
* **Tipo:** 'direct'
* **Função:** A Exchange 'direct' foi escolhida por permitir o roteamento baseado na correspondência exata entre a **Routing Key** (Chave de Roteamento da mensagem) e a **Binding Key** (Chave de Ligação da fila).

### 2. Filas e Bindings (Ligações)

O Produtor é responsável por criar as filas e estabelecer as ligações (bindings) necessárias:

| Fila | Binding Keys (Chaves de Ligação) | Eventos Recebidos |
| :--- | :--- | :--- |
| 'login_queue' | 'user.login' | **Apenas** eventos de login. |
| 'log_queue' | 'user.login', 'user.upload', 'user.logout' | **Todos** os eventos (log completo do sistema). |
'
### 3. Produtor ('produtor.py')

O produtor envia mensagens no formato **JSON**, utilizando a chave 'event' (`user.login`, `user.upload`, etc.) como a `routing_key` na publicação.

### 4. Consumidores

* **`consumidor_login.py`**: Escuta a `login_queue` e exibe o *log* formatado como `[LOGIN] [Usuário] acabou de fazer login!`.
* **`consumidor_log.py`**: Escuta a `log_queue` e exibe todos os eventos como `[LOG] [Usuário] executou o evento: [evento]`.

## 💡 Importância do Desenvolvimento

A utilização do RabbitMQ nesta arquitetura demonstra o princípio de **desacoplamento (decoupling)** em sistemas distribuídos.

* **Desacoplamento:** O Produtor não precisa saber quantos e quais consumidores estão interessados em seus eventos. Ele apenas envia para a Exchange.
* **Flexibilidade:** Permite adicionar novos consumidores e novas filas (como uma fila de "Email Marketing" que só recebe `user.upload`) sem alterar o código do Produtor.
* **Processamento Assíncrono:** Garante que a ação do usuário (ex: login) seja concluída rapidamente, e o processamento de notificações e logs ocorra em segundo plano.

## 🛠️ Como Executar o Projeto

1.  **Infraestrutura:** É necessário ter o **Docker Desktop** instalado. Inicie o container do RabbitMQ no terminal:
    ```bash
    docker run -d --name rabbitmq-activity -p 5672:5672 -p 15672:15672 rabbitmq:3-management
    ```
2.  **Bibliotecas Python:** Instale a biblioteca `pika`:
    ```bash
    pip install pika
    ```
3.  **Execução:** Abra três terminais na pasta do projeto e inicie os consumidores antes do produtor:
    ```bash
    # Terminal 1
    python consumidor_login.py
    
    # Terminal 2
    python consumidor_log.py
    
    # Terminal 3 (Último a ser iniciado)
    python produtor.py
    ```