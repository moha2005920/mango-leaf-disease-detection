
const imageInput = document.getElementById("imageInput");
const preview = document.getElementById("preview");
const predictBtn = document.getElementById("predictBtn");
const result = document.getElementById("result");

// Preview uploaded image
imageInput.addEventListener("change", function () {

    const file = this.files[0];

    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";

        result.innerHTML = "";
    }

});

// Send image to Flask API
predictBtn.addEventListener("click", async function () {

    const file = imageInput.files[0];

    if (!file) {
        alert("Please upload an image first!");
        return;
    }

    const formData = new FormData();
    formData.append("image", file);

    predictBtn.disabled = true;
    predictBtn.textContent = "Analyzing...";
    result.innerHTML = "Please wait while AI analyzes your image...";

    try {

        const response = await fetch("/predict", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed");
        }

        // Create probabilities bars
        const probabilitiesHTML = Object.entries(data.probabilities)
            .sort((a, b) => b[1] - a[1])
            .map(([className, probability]) => `
                <div class="probability-item">

                    <div class="probability-info">
                        <span>${className.replaceAll("_", " ")}</span>
                        <span>${probability.toFixed(2)}%</span>
                    </div>

                    <div class="probability-bar">
                        <div class="probability-fill"
                             style="width: ${probability}%">
                        </div>
                    </div>

                </div>
            `).join("");

        // Display prediction result
        result.innerHTML = `
            <h2>Prediction Result</h2>

            <div class="prediction-image">
                <img src="${data.image_url}" alt="Analyzed Mango Leaf">
            </div>

            <h3>${data.predicted_class.replaceAll("_", " ")}</h3>

            <p>Confidence: ${data.confidence}%</p>

            <div class="disease-details">

                <div class="info-card">
                    <h3>About the Disease</h3>
                    <p>${data.description}</p>
                </div>

                <div class="info-card">
                    <h3>Visible Symptoms</h3>
                    <p>${data.symptoms}</p>
                </div>

                <div class="info-card">
                    <h3>Recommendations</h3>
                    <p>${data.recommendation}</p>
                </div>

            </div>

            <h3>All Class Probabilities</h3>

            ${probabilitiesHTML}
        `;

    } catch (error) {

        result.innerHTML = `<p>Error: ${error.message}</p>`;

    } finally {

        predictBtn.disabled = false;
        predictBtn.textContent = "Predict Disease";

    }

});
