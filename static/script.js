async function analyzeListing() {
    const text = document.getElementById("listingText").value.trim();
    const button = document.getElementById("analyzeBtn");
    const errorMessage = document.getElementById("errorMessage");
    const resultSection = document.getElementById("resultSection");
    const resultOutput = document.getElementById("resultOutput");

    errorMessage.textContent = "";
    resultSection.classList.add("hidden");

    if (text.length < 10) {
        errorMessage.textContent = "Enter at least 10 characters.";
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing...";

    try {
        const response = await fetch("/api/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text: text })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        resultOutput.textContent = JSON.stringify(data, null, 4);
        resultSection.classList.remove("hidden");

    } catch (error) {
        errorMessage.textContent = error.message;

    } finally {
        button.disabled = false;
        button.innerHTML = 'Analyze Listing <span>→</span>';
    }
}
