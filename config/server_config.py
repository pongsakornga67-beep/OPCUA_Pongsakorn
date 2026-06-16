"""
OPC UA Server Configuration
"""

# Server settings
SERVER_NAME = "Pongsakorn_OPC_UA_Server"
SERVER_URL = "opc.tcp://localhost:4840"
NAMESPACE = "http://pongsakorn.local"

# Server capabilities
ALLOW_ANONYMOUS = True
MAX_CONNECTIONS = 10
SESSION_TIMEOUT = 3600  # 1 hour

# Node settings
ROOT_FOLDER = "Pongsakorn"
ENABLE_HISTORY = True
