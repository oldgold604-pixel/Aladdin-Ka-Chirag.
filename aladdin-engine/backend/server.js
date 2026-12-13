const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const { spawn } = require('child_process');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 5000;

// Security & Middleware
app.use(helmet());
app.use(cors());
app.use(express.json());
// Welcome Route for Root URL
app.get('/', (req, res) => {
    res.status(200).json({
        success: true,
        message: '🧞‍♂️ Aladdin Jinn Advanced Engine API is up and running!',
        endpoints: {
            health: '/api/health',
            decodePanna: 'POST /api/aladdin/decode',
            runEngine: 'GET /api/aladdin/run-engine'
        }
    });
});

// Helper function for Panna Math Decoding inside Node.js
function decodePanna(pannaString) {
    if (!pannaString || pannaString.length !== 3) {
        return { error: 'Invalid Panna format. Must be 3 digits.' };
    }
    const digits = pannaString.split('').map(Number);
    if (digits.some(isNaN)) {
        return { error: 'Non-numeric characters found in Panna.' };
    }
    const sum = digits.reduce((acc, val) => acc + val, 0);
    const ank = sum % 10;
    return {
        panna: pannaString,
        calculation: `${digits[0]} + ${digits[1]} + ${digits[2]} = ${sum}`,
        resultingAnk: ank,
        type: digits[0] !== digits[1] && digits[1] !== digits[2] && digits[0] !== digits[2] ? 'Single Panna (SP)' : 'Double/Triple Panna'
    };
}

// API Endpoint to Decode Panna
app.post('/api/aladdin/decode', (req, res) => {
    try {
        const { panna, date } = req.body;
        
        if (!panna) {
            return res.status(400).json({ success: false, message: 'Panna value is required!' });
        }

        const decodeResult = decodePanna(panna);
        if (decodeResult.error) {
            return res.status(400).json({ success: false, message: decodeResult.error });
        }

        res.status(200).json({
            success: true,
            timestamp: new Date().toISOString(),
            targetDate: date || new Date().toISOString().split('T')[0],
            analysis: decodeResult,
            message: 'Successfully decoded panna for Aladdin Jinn engine.'
        });

    } catch (err) {
        res.status(500).json({ success: false, error: err.message });
    }
});

// API Endpoint to trigger Python Scraper/Engine from Node.js
app.get('/api/aladdin/run-engine', (req, res) => {
    const pythonProcess = spawn('python', ['../python-engine/engine.py']);
    
    let dataResponse = "";
    pythonProcess.stdout.on('data', (data) => {
        dataResponse += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
        console.error(`Python Error: ${data}`);
    });

    pythonProcess.on('close', (code) => {
        res.status(200).json({
            success: true,
            exitCode: code,
            pythonOutput: dataResponse.trim(),
            message: 'Python analytics engine executed successfully.'
        });
    });
});

// Health check
app.get('/api/health', (req, res) => {
    res.status(200).json({ status: 'active', architecture: 'Hybrid Pro-Enterprise Scalable' });
});

app.listen(PORT, () => {
    console.log(`🚀 Aladdin Jinn Advanced Engine Server running smoothly on port ${PORT}`);
});
