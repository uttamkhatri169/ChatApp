const socket = io();

// Confirm connection
socket.on("connect", () => {
    console.log("✅ Connected:", socket.id);
});

// Register user AFTER connection
socket.emit("register_user", {
    user_id: USER_ID,
    display_name: DISPLAY_NAME
});

// Send message
document.getElementById("sendBtn").onclick = sendMessage;
document.getElementById("messageInput").onkeypress = (e) => {
    if (e.key === "Enter") sendMessage();
};

function sendMessage() {
    const input = document.getElementById("messageInput");
    const content = input.value.trim();
    if (!content) return;

    socket.emit("send_message", { content });
    input.value = "";
}

// Receive message (from ANY user)
socket.on("new_message", (msg) => {
    const div = document.getElementById("messages");
    
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message-bubble");
    
    if (msg.sender_id === USER_ID) {
        messageDiv.classList.add("my-message");
    } else {
        messageDiv.classList.add("other-message");
    }

    const senderSpan = document.createElement("span");
    senderSpan.classList.add("sender-name");
    senderSpan.innerText = msg.sender_name;
    
    messageDiv.appendChild(senderSpan);
    messageDiv.appendChild(document.createTextNode(msg.content));
    
    div.appendChild(messageDiv);
    scrollToBottom();
});

function scrollToBottom() {
    const div = document.getElementById("messages");
    div.scrollTop = div.scrollHeight;
}

// Scroll to bottom on load
window.onload = scrollToBottom;
