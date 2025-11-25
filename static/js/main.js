document.addEventListener("DOMContentLoaded", () => {
  const chatBody = document.getElementById("chat-body");
  const typingIndicator = document.getElementById("typing-indicator");
  const startBtn = document.getElementById("start-btn");
  const stopBtn = document.getElementById("stop-btn");
  const clearBtn = document.getElementById("clear-btn");
  const scenarioSelect = document.getElementById("scenario-select");

  let isSimulating = false;

  // --- UI UPDATER ---
  function updateButtonStates() {
    startBtn.style.display = isSimulating ? "none" : "inline-block";
    stopBtn.style.display = isSimulating ? "inline-block" : "none";
    scenarioSelect.disabled = isSimulating;
  }

  // --- SCROLL HELPER ---
  function scrollToBottom() {
    chatBody.scrollTop = chatBody.scrollHeight;
  }

  // --- START ---
  startBtn.addEventListener("click", async () => {
    if (isSimulating) return;
    isSimulating = true;
    updateButtonStates();

    // UI Feedback
    const scenarioName =
      scenarioSelect.options[scenarioSelect.selectedIndex].text;
    typingIndicator.innerText = `Initializing scenario: ${scenarioName}...`;

    try {
      const response = await fetch("/start_simulation", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ scenario: scenarioSelect.value }),
      });

      const initialMessage = await response.json();
      addMessageToChat(initialMessage);

      // Start the loop
      setTimeout(simulateChat, 1000);
    } catch (error) {
      console.error("Error:", error);
      isSimulating = false;
      updateButtonStates();
      typingIndicator.innerText = "Error starting simulation.";
    }
  });

  // --- STOP ---
  stopBtn.addEventListener("click", async () => {
    isSimulating = false;
    updateButtonStates();
    typingIndicator.innerText = "Simulation paused.";
    await fetch("/stop_simulation", { method: "POST" });
  });

  // --- CLEAR ---
  clearBtn.addEventListener("click", () => {
    chatBody.innerHTML = "";
    typingIndicator.innerText = "Chat cleared.";
  });

  // --- LOOP ---
  async function simulateChat() {
    if (!isSimulating) return;

    // Randomize typing time based on character personality (simulated)
    typingIndicator.innerText = "Someone is typing...";

    const response = await fetch("/get_next_message");

    if (response.status === 204) {
      isSimulating = false;
      updateButtonStates();
      typingIndicator.innerText = "Session ended.";
      return;
    }

    const message = await response.json();

    // Show "Newton is typing..."
    typingIndicator.innerText = `${message.sender} is typing...`;

    // Fake typing delay (1.5s to 3s)
    await new Promise((r) => setTimeout(r, Math.random() * 1500 + 1500));

    if (!isSimulating) return; // Check exit condition again

    addMessageToChat(message);
    scrollToBottom();

    // Recursive call
    setTimeout(simulateChat, 1000);
  }

  // --- RENDER MESSAGE ---
  function addMessageToChat(message) {
    const messageDiv = document.createElement("div");
    // For this generic demo, all incoming messages are "received"
    // Ideally, you'd check if message.sender == 'Me' to make it 'sent'
    messageDiv.className = "message received";

    // PFP
    const pfpImg = document.createElement("img");
    pfpImg.src = message.pfp;
    pfpImg.className = "pfp message-pfp";

    // BUBBLE
    const bubble = document.createElement("div");
    bubble.className = "message-bubble";

    // SENDER NAME
    const senderName = document.createElement("div");
    senderName.className = "sender-name";
    senderName.innerText = message.sender;

    // TEXT
    const messageText = document.createElement("span");
    messageText.className = "message-text";
    messageText.innerText = message.text;

    bubble.appendChild(senderName);
    bubble.appendChild(messageText);
    messageDiv.appendChild(pfpImg);
    messageDiv.appendChild(bubble);

    chatBody.appendChild(messageDiv);
    scrollToBottom();
  }
});
