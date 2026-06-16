"""
Flask Web Application for PLC Communication Simulation
"""

from flask import Flask, render_template, jsonify
import random
import threading
import time
from datetime import datetime

app = Flask(__name__)

# Simulated PLCs
class SimulatedPLC:
    def __init__(self, plc_id, name):
        self.plc_id = plc_id
        self.name = name
        self.status = "Online"
        self.temperature = 20.0
        self.pressure = 1013.0
        self.humidity = 50.0
        self.flow_rate = 0.0
        self.motor_speed = 0
        self.valve_position = 0
        self.error_count = 0
        self.last_update = datetime.now()
        
    def simulate(self):
        """Simulate PLC data changes"""
        # Random variations
        self.temperature += random.uniform(-0.5, 0.5)
        self.temperature = max(0, min(100, self.temperature))
        
        self.pressure += random.uniform(-2, 2)
        self.pressure = max(0, min(2000, self.pressure))
        
        self.humidity += random.uniform(-2, 2)
        self.humidity = max(0, min(100, self.humidity))
        
        self.flow_rate = 50 + random.uniform(-10, 20)
        self.flow_rate = max(0, self.flow_rate)
        
        self.motor_speed = random.randint(0, 3000)
        self.valve_position = random.randint(0, 100)
        
        # Random error
        if random.random() < 0.05:
            self.error_count += 1
        
        # Occasional disconnect
        if random.random() < 0.02:
            self.status = "Offline" if self.status == "Online" else "Online"
        
        self.last_update = datetime.now()
        
    def to_dict(self):
        return {
            "id": self.plc_id,
            "name": self.name,
            "status": self.status,
            "temperature": round(self.temperature, 2),
            "pressure": round(self.pressure, 2),
            "humidity": round(self.humidity, 2),
            "flow_rate": round(self.flow_rate, 2),
            "motor_speed": self.motor_speed,
            "valve_position": self.valve_position,
            "error_count": self.error_count,
            "last_update": self.last_update.strftime("%Y-%m-%d %H:%M:%S")
        }


# Create simulated PLCs
plcs = [
    SimulatedPLC(1, "PLC-Production-01"),
    SimulatedPLC(2, "PLC-Production-02"),
    SimulatedPLC(3, "PLC-Assembly-01"),
    SimulatedPLC(4, "PLC-Quality-Control"),
]

# Simulation thread
simulation_running = True

def simulation_loop():
    """Background simulation thread"""
    while simulation_running:
        for plc in plcs:
            plc.simulate()
        time.sleep(1)

# Start simulation thread
sim_thread = threading.Thread(target=simulation_loop, daemon=True)
sim_thread.start()


@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')


@app.route('/api/plcs')
def get_plcs():
    """Get all PLC data"""
    return jsonify({
        "plcs": [plc.to_dict() for plc in plcs],
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_plcs": len(plcs)
    })


@app.route('/api/plc/<int:plc_id>')
def get_plc(plc_id):
    """Get specific PLC data"""
    plc = next((p for p in plcs if p.plc_id == plc_id), None)
    if plc:
        return jsonify(plc.to_dict())
    return jsonify({"error": "PLC not found"}), 404


@app.route('/api/stats')
def get_stats():
    """Get overall statistics"""
    online_count = sum(1 for p in plcs if p.status == "Online")
    offline_count = len(plcs) - online_count
    total_errors = sum(p.error_count for p in plcs)
    
    return jsonify({
        "total_plcs": len(plcs),
        "online_count": online_count,
        "offline_count": offline_count,
        "total_errors": total_errors,
        "avg_temperature": round(sum(p.temperature for p in plcs) / len(plcs), 2),
        "avg_pressure": round(sum(p.pressure for p in plcs) / len(plcs), 2),
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
