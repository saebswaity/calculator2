const express = require('express');
const axios = require('axios');
const cors = require('cors');
const path = require('path');

const app = express();
const PORT = 7983;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

// Backend API URL
const BACKEND_URL = 'http://backend:6832';

// Health check endpoint for frontend
app.get('/api/health', (req, res) => {
    res.json({
        status: 'healthy',
        service: 'calculator-frontend',
        port: PORT
    });
});

// Calculator API endpoints
app.post('/api/calculate', async (req, res) => {
    try {
        const { operation, num1, num2 } = req.body;
        
        console.log(`Frontend: Sending request to backend for ${num1} ${operation} ${num2}`);
        
        const response = await axios.post(`${BACKEND_URL}/calculate`, {
            operation,
            num1,
            num2
        });
        
        console.log('Frontend: Received response from backend:', response.data);
        res.json(response.data);
        
    } catch (error) {
        console.error('Frontend: Error calling backend:', error.message);
        
        if (error.response) {
            res.status(error.response.status).json(error.response.data);
        } else {
            res.status(500).json({ 
                error: 'Backend service unavailable',
                message: 'Could not connect to calculator backend service'
            });
        }
    }
});

// Serve the main HTML file
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.listen(PORT, '0.0.0.0', () => {
    console.log(`Calculator Frontend running on port ${PORT}`);
    console.log(`Access the calculator at: http://localhost:${PORT}`);
    console.log(`Backend API URL: ${BACKEND_URL}`);
});