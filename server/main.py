"""
OPC UA Server Main Module
"""

import sys
import time
from opcua import Server
from opcua.common import NumericNodeId

sys.path.insert(0, '..')
from config.server_config import SERVER_NAME, SERVER_URL, NAMESPACE
from utils.logger import setup_logger

logger = setup_logger(__name__)


class OPCUAServer:
    def __init__(self):
        self.server = Server()
        self.logger = logger
        
    def setup(self):
        """Initialize and setup the OPC UA server"""
        self.logger.info("Setting up OPC UA Server...")
        
        # Set endpoint
        self.server.set_endpoint(SERVER_URL)
        self.logger.info(f"Endpoint set to: {SERVER_URL}")
        
        # Register namespace
        self.namespace = self.server.register_namespace(NAMESPACE)
        self.logger.info(f"Namespace registered: {NAMESPACE}")
        
        # Setup nodes
        self._setup_nodes()
        
    def _setup_nodes(self):
        """Create and setup OPC UA nodes"""
        self.logger.info("Creating nodes...")
        
        # Get objects folder
        objects = self.server.get_objects_node()
        
        # Create main folder
        self.main_folder = objects.add_folder(
            self.namespace, 
            "MainFolder",
            "Main Folder for Parameters"
        )
        
        # Create some variables
        self.temperature = self.main_folder.add_variable(
            self.namespace,
            "Temperature",
            0.0,
            ua_type="Double"
        )
        self.temperature.set_writable()
        
        self.pressure = self.main_folder.add_variable(
            self.namespace,
            "Pressure",
            0.0,
            ua_type="Double"
        )
        self.pressure.set_writable()
        
        self.humidity = self.main_folder.add_variable(
            self.namespace,
            "Humidity",
            0.0,
            ua_type="Double"
        )
        self.humidity.set_writable()
        
        self.logger.info("Nodes created successfully")
        
    def start(self):
        """Start the OPC UA server"""
        self.logger.info("Starting OPC UA Server...")
        self.server.start()
        self.logger.info(f"OPC UA Server started at {SERVER_URL}")
        
    def stop(self):
        """Stop the OPC UA server"""
        self.logger.info("Stopping OPC UA Server...")
        self.server.stop()
        self.logger.info("OPC UA Server stopped")
        
    def update_values(self):
        """Update node values (example)"""
        import random
        
        temp_val = 20 + random.uniform(-5, 5)
        pressure_val = 1013 + random.uniform(-10, 10)
        humidity_val = 50 + random.uniform(-20, 20)
        
        self.temperature.set_value(temp_val)
        self.pressure.set_value(pressure_val)
        self.humidity.set_value(humidity_val)
        
        self.logger.debug(
            f"Updated - Temperature: {temp_val:.2f}, "
            f"Pressure: {pressure_val:.2f}, Humidity: {humidity_val:.2f}"
        )


def main():
    """Main entry point"""
    server = OPCUAServer()
    
    try:
        server.setup()
        server.start()
        
        logger.info("Server running. Press Ctrl+C to stop.")
        
        # Keep server running and update values
        counter = 0
        while True:
            time.sleep(5)
            counter += 1
            server.update_values()
            
            if counter % 12 == 0:  # Every 60 seconds
                logger.info("Server is running normally...")
                
    except KeyboardInterrupt:
        logger.info("\nKeyboard interrupt received")
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
    finally:
        server.stop()
        logger.info("Application terminated")


if __name__ == "__main__":
    main()
