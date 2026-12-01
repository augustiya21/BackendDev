const ws = new WebSocket("ws://localhost:8081");

const status = document.getElementById("status");
const messages = document.getElementById("messages");

ws.onopen = function () {
    status.innerText = "Connected to WebSocket Server!";
    console.log("Connected!");
};

ws.onmessage = function (event) {
    const message = document.createElement("p");
    message.innerText = event.data;
    messages.appendChild(message);
    messages.scrollTop = messages.scrollHeight;
    console.log("Received:", event.data);
};

ws.onerror = function (error) {
    console.log("WebSocket error:", error);
};

ws.onclose = function () {
    status.innerText = "Disconnected!";
    console.log("Connection closed");
};

function sendMessage() {
    const username = document.getElementById("username").value.trim();
    const input = document.getElementById("message");
    const text = input.value.trim();

    if (username === "" || text === "") {
        alert("Enter your name and message!");
        return;
    }

    if (ws.readyState === WebSocket.OPEN) {
        ws.send(username + ": " + text);
        input.value = "";
    } else {
        alert("WebSocket is not connected yet.");
    }
}
