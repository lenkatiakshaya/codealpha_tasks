
const input = document.getElementById("userInput");
const messages = document.getElementById("messages");
const welcome = document.getElementById("welcome");
const sendButton = document.getElementById("sendButton");
const chatArea = document.getElementById("chatArea");

function addMessage(text, sender) {
    const message = document.createElement("div");
    message.className = "message " + sender;

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = sender === "user" ? "👤" : "✚";

    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.textContent = text;

    message.appendChild(avatar);
    message.appendChild(bubble);

    messages.appendChild(message);

    chatArea.scrollTop = chatArea.scrollHeight;
}

async function sendMessage() {
    const question = input.value.trim();

    if (!question) return;

    welcome.style.display = "none";

    addMessage(question, "user");

    input.value = "";
    sendButton.disabled = true;

    const loading = document.createElement("div");
    loading.className = "message";
    loading.id = "loadingMessage";

    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.textContent = "CareBot is thinking...";

    loading.appendChild(bubble);
    messages.appendChild(loading);

    chatArea.scrollTop = chatArea.scrollHeight;

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.answer || "Something went wrong.");
        }

        addMessage(data.answer, "bot");

    } catch (error) {
        addMessage(
            "Unable to connect to the server. Please try again.",
            "bot"
        );
    } finally {
        loading.remove();
        sendButton.disabled = false;
        input.focus();
    }
}

function sendSuggestion(question) {
    input.value = question;
    sendMessage();
}

function newChat() {
    messages.innerHTML = "";
    welcome.style.display = "block";
    input.value = "";
    input.focus();
}

input.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});
