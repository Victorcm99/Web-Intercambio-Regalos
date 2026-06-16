const statusEl = document.getElementById("status");
const pageBody = document.body;

function showStatus(message, type = "") {
  statusEl.textContent = message;
  statusEl.className = `status-card ${type}`;
}

document.getElementById("registerBtn").addEventListener("click", async () => {
  const name = document.getElementById("name").value.trim();
  const password = document.getElementById("password").value.trim();

  if (!name || !password) {
    showStatus("Por favor, escribe tu nombre y contraseña.", "error");
    return;
  }

  try {
    const res = await fetch("/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, password }),
    });

    const data = await res.json();

    if (res.ok) {
      showStatus(data.message, "success");
    } else {
      showStatus(data.detail || "Error al registrar.", "error");
    }
  } catch (err) {
    showStatus("Error de conexión con el servidor.", "error");
  }
});

document.getElementById("recipientBtn").addEventListener("click", async () => {
  const name = document.getElementById("name").value.trim();
  const password = document.getElementById("password").value.trim();

  if (!name || !password) {
    showStatus("Por favor, escribe tu nombre y contraseña.", "error");
    return;
  }

  pageBody.classList.add("gift-open");
  showStatus("Abriendo tu sorpresa...");

  try {
    const res = await fetch("/recipient", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, password }),
    });

    const data = await res.json();

    if (res.ok) {
      showStatus(`Te toca regalar a: ${data.recipient}`, "success");
    } else {
      pageBody.classList.remove("gift-open");
      showStatus(data.detail || "Error al obtener destinatario.", "error");
    }
  } catch (err) {
    pageBody.classList.remove("gift-open");
    showStatus("Error de conexión con el servidor.", "error");
  }
});
