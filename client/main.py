"""
OPC UA Client Main Module
"""

import sys
import time

sys.path.insert(0, '..')
from opcua import Client
from config.client_config import SERVER_URL, CONNECTION_TIMEOUT
from utils.logger import setup_logger

logger = setup_logger(__name__)


class OPCUAClient:
    def __init__(self):
        self.client = Client(SERVER_URL)
        self.logger = logger
        self.connected = False
        
    def connect(self):
        """Connect to OPC UA server"""
        try:
            self.logger.info(f"Connecting to {SERVER_URL}...")
            self.client.connect()
            self.connected = True
            self.logger.info("Connected successfully!")
            return True
        except Exception as e:
            self.logger.error(f"Connection failed: {e}")
            self.connected = False
            return False
            
    def disconnect(self):
        """Disconnect from OPC UA server"""
        try:
            if self.connected:
                self.client.disconnect()
                self.connected = False
                self.logger.info("Disconnected successfully")
        except Exception as e:
            self.logger.error(f"Disconnection error: {e}")
            
    def read_variable(self, node_path):
        """
        Read a variable from server
        
        Args:
            node_path: Full path to node (e.g., "ns=2;s=MainFolder/Temperature")
            
        Returns:
            Node value or None if failed
        """
        try:
            if not self.connected:
                self.logger.warning("Not connected to server")
                return None
                
            node = self.client.get_node(node_path)
            value = node.get_value()
            self.logger.info(f"Read {node_path}: {value}")
            return value
        except Exception as e:
            self.logger.error(f"Read failed for {node_path}: {e}")
            return None
            
    def write_variable(self, node_path, value):
        """
        Write a variable to server
        
        Args:
            node_path: Full path to node
            value: Value to write
            
        Returns:
            True if successful, False otherwise
        """
        try:
            if not self.connected:
                self.logger.warning("Not connected to server")
                return False
                
            node = self.client.get_node(node_path)
            node.set_value(value)
            self.logger.info(f"Write {node_path}: {value}")
            return True
        except Exception as e:
            self.logger.error(f"Write failed for {node_path}: {e}")
            return False
            
    def browse_nodes(self, node_path="i=84"):
        """
        Browse server nodes
        
        Args:
            node_path: Starting node path (default is Objects)
        """
        try:
            if not self.connected:
                self.logger.warning("Not connected to server")
                return
                
            node = self.client.get_node(node_path)
            self.logger.info(f"\nBrowsing nodes from: {node.get_browse_name()}")
            self._browse_recursive(node, level=0)
        except Exception as e:
            self.logger.error(f"Browse failed: {e}")
            
    def _browse_recursive(self, node, level=0, max_depth=3):
        """Recursively browse nodes"""
        if level > max_depth:
            return
            
        try:
            children = node.get_children()
            for child in children:
                indent = "  " * level
                try:
                    name = child.get_browse_name()
                    print(f"{indent}- {name}")
                except:
                    pass
                self._browse_recursive(child, level + 1, max_depth)
        except:
            pass


def main():
    """Main entry point"""
    client = OPCUAClient()
    
    try:
        # Connect to server
        if not client.connect():
            logger.error("Failed to connect to server")
            return
            
        time.sleep(1)
        
        # Browse available nodes
        logger.info("\n=== Browsing Nodes ===")
        client.browse_nodes()
        
        # Read some values
        logger.info("\n=== Reading Values ===")
        client.read_variable("ns=2;s=MainFolder/Temperature")
        client.read_variable("ns=2;s=MainFolder/Pressure")
        client.read_variable("ns=2;s=MainFolder/Humidity")
        
        # Write and read back
        logger.info("\n=== Writing Values ===")
        client.write_variable("ns=2;s=MainFolder/Temperature", 25.5)
        time.sleep(0.5)
        client.read_variable("ns=2;s=MainFolder/Temperature")
        
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
    finally:
        client.disconnect()
        logger.info("Client terminated")


if __name__ == "__main__":
    main()
