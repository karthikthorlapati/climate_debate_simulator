// Global variable to hold the transcript for downloading
let currentTranscript = "";

document.getElementById('start-btn').addEventListener('click', async () => {
    const topic = document.getElementById('topic').value;
    const rounds = parseInt(document.getElementById('rounds').value);
    const box = document.getElementById('debate-box');
    const btn = document.getElementById('start-btn');
    const dlBtn = document.getElementById('download-btn');

    if (!topic) {
        alert("Please enter a debate topic.");
        return;
    }

    // Prepare UI
    btn.disabled = true;
    dlBtn.style.display = "none";
    box.innerHTML = `
        <div class="loading">
            ⏳ The agents are analyzing policy documents and preparing arguments...<br>
            <small>This may take 1-3 minutes depending on your CPU/GPU speed.</small>
        </div>`;

    try {
        const response = await fetch('/debate/start', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ topic, rounds })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Server Error: The AI failed to respond.");
        }

        // Clear loading and reset transcript
        box.innerHTML = "";
        currentTranscript = `DEBATE TRANSCRIPT\nTopic: ${topic}\nDate: ${new Date().toLocaleString()}\n`;
        currentTranscript += `==================================================\n\n`;

        data.messages.forEach(msg => {
            // 1. Update the UI
            const div = document.createElement('div');
            div.className = `message ${msg.agent.toLowerCase()}`;
            const timeStr = new Date(msg.timestamp).toLocaleTimeString();
            
            div.innerHTML = `
                <div class="meta">ROUND ${msg.round} | ${msg.agent} | Stance: ${msg.stance.toUpperCase()}</div>
                <div class="content">${msg.message}</div>
                <div class="time">${timeStr}</div>
            `;
            box.appendChild(div);

            // 2. Build the text transcript for download
            currentTranscript += `Round ${msg.round} | ${msg.agent} (${msg.stance.toUpperCase()})\n`;
            currentTranscript += `Time: ${timeStr}\n`;
            currentTranscript += `${msg.message}\n`;
            currentTranscript += `--------------------------------------------------\n\n`;
        });

        // Show download button
        dlBtn.style.display = "inline-block";

    } catch (err) {
        box.innerHTML = `
            <div style="background: #ffebee; color: #c62828; padding: 20px; border-radius: 8px; border: 1px solid #c62828;">
                <h3>⚠️ Connection Error</h3>
                <p>${err.message}</p>
                <p>Check the Docker terminal logs for details. Make sure Ollama has the model pulled.</p>
            </div>`;
    } finally {
        btn.disabled = false;
    }
});

// Download Logic
document.getElementById('download-btn').addEventListener('click', () => {
    if (!currentTranscript) return;
    
    const blob = new Blob([currentTranscript], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    
    a.href = url;
    a.download = `climate_debate_${new Date().getTime()}.txt`;
    document.body.appendChild(a);
    a.click();
    
    // Clean up
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
});