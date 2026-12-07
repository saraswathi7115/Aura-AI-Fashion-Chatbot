async function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value.trim();
    if (!message) return;

    input.value = "";

    // Add user message
    addMessage("You: " + message, "user");

    // Show typing indicator
    showTyping();

    try {
        const res = await fetch("http://127.0.0.1:5000/ask", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: message })
        });

        hideTyping();

        if (!res.ok) {
            const errorData = await res.json().catch(() => null);
            addMessage("Error: " + (errorData?.error || "Server error " + res.status), "bot");
            return;
        }

        const data = await res.json();
        addMessage("Aura: " + data.reply, "bot");

    } catch (err) {
        hideTyping();
        addMessage("Error connecting to server.", "bot");
    }
}

// Utility to add messages
function addMessage(text, type) {
    const chatArea = document.getElementById("chatArea");

    chatArea.innerHTML += `<div class="message ${type}">${text}</div>`;
    chatArea.scrollTop = chatArea.scrollHeight; // Auto scroll
}

// Typing indicator
function showTyping() {
    const chatArea = document.getElementById("chatArea");
    chatArea.innerHTML += `<div id="typing" class="typing">✨ Aura is typing…</div>`;
    chatArea.scrollTop = chatArea.scrollHeight;
}

function hideTyping() {
    const typing = document.getElementById("typing");
    if (typing) typing.remove();
}

document.getElementById("userInput").addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        sendMessage();
    }
});
