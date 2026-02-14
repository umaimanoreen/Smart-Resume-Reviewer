document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');
    const typingIndicator = document.getElementById('typing-indicator');
    const fileInput = document.getElementById('resume-upload');

    // Handle File Upload
    fileInput.addEventListener('change', async (e) => {
        const file = e.target.files[0];
        if (!file) return;

        // Visual feedback
        appendMessage(`Uploading: ${file.name}...`, 'user');
        typingIndicator.style.display = 'block';

        const formData = new FormData();
        formData.append('resume', file);

        try {
            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });
            const data = await response.json();

            // Simulate slight delay
            setTimeout(() => {
                appendMessage(data.message || data.error, 'bot');
                typingIndicator.style.display = 'none';
            }, 1000);

        } catch (error) {
            console.error('Error:', error);
            appendMessage("Failed to upload file.", 'bot');
            typingIndicator.style.display = 'none';
        }
    });

    // Handle Chat
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const msg = userInput.value.trim();
        if (!msg) return;

        // 1. Add User Message
        appendMessage(msg, 'user');
        userInput.value = '';
        typingIndicator.style.display = 'block';

        try {
            // 2. Send to API
            const response = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: msg })
            });

            const data = await response.json();

            // 3. Add Bot Response
            setTimeout(() => {
                appendMessage(data.response, 'bot');
                typingIndicator.style.display = 'none';
            }, 600);

        } catch (error) {
            console.error('Error:', error);
            appendMessage("Sorry, something went wrong. Please check your connection.", 'bot');
            typingIndicator.style.display = 'none';
        }
    });

    function appendMessage(text, sender) {
        const msgDiv = document.createElement('div');
        msgDiv.classList.add('message', `${sender}-message`);

        const timestamp = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

        // Convert newlines to <br> for bot messages
        const formattedText = text.replace(/\n/g, '<br>');

        msgDiv.innerHTML = `
            <div class="message-content">
                ${formattedText}
            </div>
            <div class="timestamp">${timestamp}</div>
        `;

        chatBox.appendChild(msgDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }
});
