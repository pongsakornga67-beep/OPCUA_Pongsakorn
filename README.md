# OPC UA Python Project by Pongsakorn

A complete OPC UA (Open Platform Communications Unified Architecture) implementation using Python and FreeOpcUa library.

## Features

- **OPC UA Server**: Full-featured server with custom nodes
- **OPC UA Client**: Client for reading/writing node values
- **Node Management**: Easy node creation and management
- **Async Support**: Built-in async/await support for operations

## Project Structure

```
OPCUA_Pongsakorn/
├── server/              # OPC UA Server implementation
├── client/              # OPC UA Client implementation
├── utils/               # Utility functions
├── config/              # Configuration files
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Installation

### 1. Create Virtual Environment

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Running the Server

```bash
python server/main.py
```

### Running the Client

```bash
python client/main.py
```

## Configuration

Edit configuration files in the `config/` directory:
- `server_config.py` - Server settings
- `client_config.py` - Client settings

## Dependencies

- **freeopcua** (0.7.4) - Open-source Python OPC UA library
- **python-dateutil** (2.8.2) - Date utilities
- **pytz** (2023.3) - Timezone support

## License

MIT License

## Author

Pongsakorn
