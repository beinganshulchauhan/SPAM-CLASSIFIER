document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('smsForm');
    const predictBtn = document.getElementById('predictBtn');
    const resultDiv = document.getElementById('result');
    const loadingDiv = document.getElementById('loading');
    const errorDiv = document.getElementById('error');
    const predResult = document.getElementById('predResult');
    const confidenceBar = document.getElementById('confidenceBar');
    const confidenceText = document.getElementById('confidenceText');
    const predSms = document.getElementById('predSms');

    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        const sms = document.getElementById('smsInput').value.trim();
        if (!sms) return;

        // Show loading
        loadingDiv.style.display = 'block';
        resultDiv.style.display = 'none';
        errorDiv.style.display = 'none';
        predictBtn.disabled = true;
        predictBtn.textContent = 'Classifying...';

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ sms: sms })
            });

            const data = await response.json();

            if (response.ok) {
                // Show result
                predResult.textContent = data.result;
                predResult.className = data.result === 'Spam' ? 'spam' : 'ham';
                confidenceText.textContent = `Confidence: ${data.confidence}`;
                confidenceBar.style.width = data.confidence;
                confidenceBar.setAttribute('aria-valuenow', parseFloat(data.confidence));
                confidenceBar.className = 'progress-bar bg-success';
                if (data.result === 'Spam') {
                    confidenceBar.className += ' bg-danger';
                }
                predSms.textContent = data.sms;
                resultDiv.style.display = 'block';
            } else {
                throw new Error(data.error || 'Prediction failed');
            }
        } catch (err) {
            errorDiv.textContent = err.message;
            errorDiv.style.display = 'block';
        } finally {
            loadingDiv.style.display = 'none';
            predictBtn.disabled = false;
            predictBtn.textContent = 'Classify';
        }
    });
});

