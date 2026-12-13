const express = require('express');
const { spawn } = require('child_process');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());
app.use(express.static(path.join(__dirname, '../../public')));

app.get('/api/run-engine', (req, res) => {
    const pythonScriptPath = path.join(__dirname, '../../python-engine/engine.py');
    const pythonProcess = spawn('python', [pythonScriptPath]);

    let dataResult = '';
    let errorResult = '';

    pythonProcess.stdout.on('data', (data) => {
        dataResult += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
        errorResult += data.toString();
    });

    pythonProcess.on('close', (code) => {
        if (code !== 0) {
            return res.status(500).json({ success: false, error: errorResult || 'Python execution failed' });
        }
        try {
            const parsedData = JSON.parse(dataResult);
            res.json(parsedData);
        } catch (e) {
            res.status(500).json({ success: false, rawOutput: dataResult });
        }
    });
});

app.listen(PORT, () => {
    console.log(`🧞‍♂️ Aladdin Cyberpunk Math Engine running on port ${PORT}`);
});
