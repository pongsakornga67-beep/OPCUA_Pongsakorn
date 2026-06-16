# PLC Web Dashboard

Real-time web-based dashboard for monitoring multiple simulated PLCs with live data updates.

## Features

- 🎨 Modern, responsive UI
- 📊 Real-time data visualization
- 🔄 Live updates every 1 second
- 📈 Multiple PLC monitoring (4 PLCs simulated)
- 📱 Mobile-friendly design
- ⚡ Fast and lightweight

## Simulated Parameters

Each PLC simulates the following parameters:
- **Temperature** (°C) - 0-100°C
- **Pressure** (hPa) - 0-2000 hPa
- **Humidity** (%) - 0-100%
- **Flow Rate** (L/min) - Variable
- **Motor Speed** (RPM) - 0-3000 RPM
- **Valve Position** (%) - 0-100%
- **Error Count** - Cumulative errors

## Installation

### Install Flask

```bash
pip install -r requirements.txt
```

Or manually install:

```bash
pip install Flask==3.0.0 Werkzeug==3.0.1
```

## Running

### Start the Flask web server

```bash
python web_app/app.py
```

The dashboard will be available at: **http://localhost:5000**

## API Endpoints

- `GET /` - Main dashboard page
- `GET /api/plcs` - Get all PLCs data
- `GET /api/plc/<id>` - Get specific PLC data
- `GET /api/stats` - Get overall statistics

## Default Simulated PLCs

1. **PLC-Production-01** - Production line 1
2. **PLC-Production-02** - Production line 2
3. **PLC-Assembly-01** - Assembly line
4. **PLC-Quality-Control** - Quality control station

## Dashboard Features

### Statistics Section
- Total number of PLCs
- Online/Offline count
- Total system errors
- Average temperature and pressure

### PLC Cards
Each PLC is displayed in a card showing:
- PLC name and status
- Real-time parameters
- Last update timestamp

### Status Indicators
- 🟢 Green = Online
- 🔴 Red = Offline

## Customization

### Add More PLCs

Edit `web_app/app.py`:

```python
plcs = [
    SimulatedPLC(1, "PLC-Production-01"),
    SimulatedPLC(2, "PLC-Production-02"),
    # Add more here
]
```

### Change Update Interval

Edit `web_app/static/js/dashboard.js`:

```javascript
const REFRESH_INTERVAL = 1000; // milliseconds
```

### Modify Simulation Logic

Edit the `simulate()` method in `SimulatedPLC` class in `web_app/app.py`.

## Project Structure

```
web_app/
├── app.py              # Flask backend application
├── templates/
│   └── index.html      # Main dashboard HTML
├── static/
│   ├── css/
│   │   └── style.css   # Dashboard styling
│   └── js/
│       └── dashboard.js # Real-time updates logic
└── README.md          # This file
```

## Browser Support

- Chrome/Chromium ✅
- Firefox ✅
- Safari ✅
- Edge ✅

## Performance

- Lightweight: ~50KB total (HTML + CSS + JS)
- Efficient polling: 1 second refresh interval
- Smooth animations and transitions
- No heavy dependencies

## Troubleshooting

### Port already in use
```bash
# Use different port
python web_app/app.py  # Edit app.py to change port
```

### Missing dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Dashboard not updating
- Check browser console for errors (F12)
- Ensure Flask server is running
- Try refreshing the page

## License

MIT License

## Author

Pongsakorn
