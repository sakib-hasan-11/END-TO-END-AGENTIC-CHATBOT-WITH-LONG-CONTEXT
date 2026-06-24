document.addEventListener("DOMContentLoaded", async () => {

    const container = document.getElementById("floating-button");

    const html = await fetch("components/button.html").then(r => r.text());

    container.innerHTML = html;

    await initializeWidget();

});

async function initializeWidget() {

    const widget = document.getElementById("widgetContainer");

    const openBtn = document.getElementById("contactButton");

    const closeBtn = document.getElementById("closeChat");

    const sendBtn = document.getElementById("sendButton");

    const input = document.getElementById("messageInput");

    const thinking = document.getElementById("thinking");

    const chatBody = document.getElementById("chatMessages");

    const CHAT_URL = `${window.API_URL}/chat/message`;

    // -------------------------
    // Open Chat
    // -------------------------

    openBtn.onclick = () => {

        widget.classList.add("open");

        input.focus();

        scrollBottom();

    };

    // -------------------------
    // Close Chat
    // -------------------------

    closeBtn.onclick = () => {

        widget.classList.remove("open");

    };

    // -------------------------
    // Send
    // -------------------------

    sendBtn.onclick = sendMessage;

    input.addEventListener("keypress", function (e) {

        if (e.key === "Enter") {

            sendMessage();

        }

    });

    // -------------------------
    // Load History
    // -------------------------

    async function loadHistory() {

        try {

            const response = await fetch(
                `${window.API_URL}/chat/history/${window.USER_ID}`
            );

            const history = await response.json();

            console.log("History:", history);

            chatBody.innerHTML = "";

            history.forEach(msg => {

                if (msg.role === "system") return;

                addMessage(msg.role, msg.content);

            });

            scrollBottom();

        }

        catch (err) {

            console.error(err);

        }

    }

    // -------------------------
    // Send Message
    // -------------------------

    async function sendMessage() {

        const text = input.value.trim();

        if (!text) return;

        addMessage("user", text);

        input.value = "";

        thinking.style.display = "block";

        scrollBottom();

        try {

            const response = await fetch(CHAT_URL, {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({

                    user_id: window.USER_ID,

                    message: text

                })

            });

            // const data = await response.json();

            // thinking.style.display = "none";

            // addMessage("assistant", data.response);

            const data = await response.json();

            thinking.style.display = "none";

            addMessage("assistant", data.response);

            // Give the backend a moment to finish the background task
            setTimeout(async () => {

                await loadHistory();

            }, 300);

        }

        catch (err) {

            thinking.style.display = "none";

            addMessage(
                "assistant",
                "Something went wrong."
            );

            console.error(err);

        }

        scrollBottom();

    }

    // -------------------------
    // Add Message
    // -------------------------

    function addMessage(role, text) {

        const wrapper = document.createElement("div");

        wrapper.className = `message ${role}`;

        const bubble = document.createElement("span");

        bubble.textContent = text;

        wrapper.appendChild(bubble);

        chatBody.appendChild(wrapper);

    }

    // -------------------------
    // Scroll
    // -------------------------

    function scrollBottom() {

        requestAnimationFrame(() => {

            chatBody.scrollTop = chatBody.scrollHeight;

        });

    }

    // -------------------------
    // Initial History
    // -------------------------

    await loadHistory();

}