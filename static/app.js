
async function processRequest() {

    const messageInput = document.getElementById("message");
    const resultDiv = document.getElementById("result");
    const button = document.getElementById("processButton");

    const message = messageInput.value.trim();

    // Check whether the input is empty
    if (!message) {
        resultDiv.textContent = "Please enter a message.";
        return;
    }

    button.disabled = true;
    button.textContent = "Processing...";
    resultDiv.replaceChildren();

    try {

        // Send JSON request to FastAPI
        const response = await fetch("/process", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        const data = await response.json();

        // Create result card
        const card = document.createElement("div");
        card.className = "result-card";

        const heading = document.createElement("h3");
        heading.textContent = "Analyseergebnis";
        card.appendChild(heading);

        // Function for creating result rows
        function addRow(label, value, className = "") {

            const row = document.createElement("div");
            row.className = "result-row";

            const labelElement = document.createElement("div");
            labelElement.className = "result-label";
            labelElement.textContent = label;

            const valueElement = document.createElement("div");
            valueElement.className = `result-value ${className}`;
            valueElement.textContent = value ?? "—";

            row.append(labelElement, valueElement);
            card.appendChild(row);
        }

        const statusClass =
            data.status === "processed"
                ? "status-success"
                : "status-warning";

        addRow("Kategorie", data.category);
        addRow("Status", data.status, statusClass);
        addRow(
            "Wissensquelle",
            data.source || "Keine Quelle gefunden"
        );
        addRow(
            "Nächster Schritt",
            data.next_step || data.message || "Keine Angabe"
        );

        resultDiv.replaceChildren(card);

    } catch (error) {

        const errorCard = document.createElement("div");
        errorCard.className = "result-card status-warning";
        errorCard.textContent =
            `Fehler bei der Verarbeitung: ${error.message}`;

        resultDiv.replaceChildren(errorCard);

        console.error(error);

    } finally {

        button.disabled = false;
        button.textContent = "Anfrage analysieren";

    }
}