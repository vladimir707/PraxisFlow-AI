
async function processRequest() {

    const messageInput = document.getElementById("message");
    const resultDiv = document.getElementById("result");
    const button = document.getElementById("processButton");

    const message = messageInput.value.trim();

    // Check whether the input is empty
    if (!message) {
        resultDiv.innerHTML = "<p>Please enter a message.</p>";
        return;
    }

    button.disabled = true;
    button.textContent = "Processing...";

    resultDiv.innerHTML = "";

    try {

        // Send request to FastAPI
        const response = await fetch(
            "/process?message=" + encodeURIComponent(message),
            {
                method: "POST"
            }
        );

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        // Convert JSON response into JavaScript object
        const data = await response.json();

        // Determine status style
        const statusClass =
            data.status === "processed"
                ? "status-success"
                : "status-warning";

        // Display results
        resultDiv.innerHTML = `
            <div class="result-card">

                <h3>Analyseergebnis</h3>

                <div class="result-row">
                    <div class="result-label">Kategorie</div>
                    <div class="result-value">
                        ${data.category}
                    </div>
                </div>

                <div class="result-row">
                    <div class="result-label">Status</div>
                    <div class="result-value ${statusClass}">
                        ${data.status}
                    </div>
                </div>

                <div class="result-row">
                    <div class="result-label">Wissensquelle</div>
                    <div class="result-value">
                        ${data.source || "Keine Quelle gefunden"}
                    </div>
                </div>

                <div class="result-row">
                    <div class="result-label">Nächster Schritt</div>
                    <div class="result-value">
                        ${data.next_step}
                    </div>
                </div>

            </div>
        `;

    } catch (error) {

        resultDiv.innerHTML = `
            <div class="result-card status-warning">
                Fehler bei der Verarbeitung: ${error.message}
            </div>
        `;

        console.error(error);

    } finally {

        button.disabled = false;
        button.textContent = "Anfrage analysieren";

    }
}
