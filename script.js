
async function sendMessage() {

    const input = document.getElementById("question");
    const chatBox = document.getElementById("chat-box");

    const question = input.value.trim();

    if (!question) return;

    const userMessage = document.createElement("div");
    userMessage.className = "user-message";
    userMessage.textContent = question;

    chatBox.appendChild(userMessage);

    input.value = "";

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Something went wrong");
        }

        const botMessage = document.createElement("div");
        botMessage.className = "bot-message";

        botMessage.textContent =
            result.answer +
            "\n\nConfidence: " + result.confidence + "%" +
            "\nStatus: " + result.status;

        chatBox.appendChild(botMessage);

    } catch (error) {

        const errorMessage = document.createElement("div");
        errorMessage.className = "bot-message";
        errorMessage.textContent = error.message;

        chatBox.appendChild(errorMessage);
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}


document.getElementById("question").addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});
