const WebSocket = require("ws");

const wss = new WebSocket.Server({ port: 8081 });

console.log("WebSocket server running on port 8081");

wss.on("connection", (socket) => {
    console.log("A user connected!");

    socket.on("message", (rawMessage) => {
        let message;
        try {
            message = JSON.parse(rawMessage.toString());
        } catch {
            return;
        }

        const payload = JSON.stringify({
            name: String(message.name || "Guest").slice(0, 24),
            text: String(message.text || "").slice(0, 1000),
            time: new Date().toISOString()
        });

        wss.clients.forEach((client) => {
            if (client.readyState === WebSocket.OPEN) {
                client.send(payload);
            }
        });
    });

    socket.on("close", () => console.log("A user disconnected!"));
});
