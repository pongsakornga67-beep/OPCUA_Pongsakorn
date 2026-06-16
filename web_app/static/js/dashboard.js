/**
 * PLC Dashboard JavaScript
 * Real-time data updates and visualization
 */

const REFRESH_INTERVAL = 1000; // 1 second
let refreshTimer = null;

/**
 * Initialize dashboard on page load
 */
document.addEventListener('DOMContentLoaded', () => {
    console.log('Dashboard initialized');
    updateDashboard();
    refreshTimer = setInterval(updateDashboard, REFRESH_INTERVAL);
});

/**
 * Update entire dashboard
 */
async function updateDashboard() {
    try {
        // Fetch PLC data
        const plcResponse = await fetch('/api/plcs');
        const plcData = await plcResponse.json();
        
        // Fetch statistics
        const statsResponse = await fetch('/api/stats');
        const statsData = await statsResponse.json();
        
        // Update UI
        updateStatistics(statsData);
        updatePLCGrid(plcData.plcs);
        updateTimestamp(plcData.timestamp);
        setConnectionStatus(true);
        
    } catch (error) {
        console.error('Error updating dashboard:', error);
        setConnectionStatus(false);
    }
}

/**
 * Update statistics cards
 */
function updateStatistics(stats) {
    document.getElementById('totalPLCs').textContent = stats.total_plcs;
    document.getElementById('onlineCount').textContent = stats.online_count;
    document.getElementById('offlineCount').textContent = stats.offline_count;
    document.getElementById('totalErrors').textContent = stats.total_errors;
}

/**
 * Update PLC grid with current data
 */
function updatePLCGrid(plcs) {
    const grid = document.getElementById('plcGrid');
    
    plcs.forEach((plc, index) => {
        let card = document.getElementById(`plc-${plc.id}`);
        
        // Create card if doesn't exist
        if (!card) {
            card = createPLCCard(plc, index);
            grid.appendChild(card);
        }
        
        // Update card data
        updatePLCCard(card, plc);
    });
}

/**
 * Create a new PLC card from template
 */
function createPLCCard(plc, index) {
    const template = document.getElementById('plcCardTemplate');
    const card = template.content.cloneNode(true);
    
    const div = document.createElement('div');
    div.id = `plc-${plc.id}`;
    div.appendChild(card);
    
    return div.firstElementChild;
}

/**
 * Update existing PLC card with new data
 */
function updatePLCCard(card, plc) {
    // Header
    card.querySelector('#plcName').textContent = plc.name;
    
    // Status badge
    const badge = card.querySelector('#statusBadge');
    badge.textContent = plc.status;
    badge.className = `status-badge ${plc.status.toLowerCase()}`;
    
    // Parameters
    card.querySelector('#temperature').textContent = plc.temperature;
    card.querySelector('#pressure').textContent = plc.pressure;
    card.querySelector('#humidity').textContent = plc.humidity;
    card.querySelector('#flowRate').textContent = plc.flow_rate;
    card.querySelector('#motorSpeed').textContent = plc.motor_speed;
    card.querySelector('#valvePosition').textContent = plc.valve_position;
    card.querySelector('#errors').textContent = plc.error_count;
    
    // Last update
    card.querySelector('#lastUpdate').textContent = `Updated: ${plc.last_update}`;
    
    // Add animation if data changed
    card.style.animation = 'none';
    setTimeout(() => {
        card.style.animation = 'slideUp 0.3s ease';
    }, 10);
}

/**
 * Update timestamp
 */
function updateTimestamp(timestamp) {
    document.getElementById('lastUpdate').textContent = timestamp;
}

/**
 * Set connection status
 */
function setConnectionStatus(connected) {
    const status = document.getElementById('connectionStatus');
    if (connected) {
        status.textContent = '● Connected';
        status.classList.remove('disconnected');
    } else {
        status.textContent = '● Disconnected';
        status.classList.add('disconnected');
    }
}

/**
 * Handle page unload - stop refresh
 */
window.addEventListener('beforeunload', () => {
    if (refreshTimer) {
        clearInterval(refreshTimer);
    }
});

/**
 * Format number with 2 decimal places
 */
function formatNumber(num) {
    return parseFloat(num).toFixed(2);
}

/**
 * Get status color based on value
 */
function getStatusColor(status) {
    switch (status.toLowerCase()) {
        case 'online':
            return '#27ae60';
        case 'offline':
            return '#e74c3c';
        default:
            return '#3498db';
    }
}

console.log('Dashboard script loaded');
