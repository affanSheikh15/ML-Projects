const form = document.getElementById("predictForm");
const resultDiv = document.getElementById("result");

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const formData = new FormData(form);
  const data = Object.fromEntries(formData.entries());

  // Convert numeric fields properly
  data.timeliness_score = parseFloat(data.timeliness_score);
  data.quality_score = parseFloat(data.quality_score);
  data.skill_count = parseInt(data.skill_count);
  data.success_ratio_norm = parseFloat(data.success_ratio_norm);
  data.budget_usd = parseFloat(data.budget_usd);
  data.client_rating = parseFloat(data.client_rating);

  try {
    const res = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    if (!res.ok) throw new Error("API error");

    const result = await res.json();
    resultDiv.innerHTML = `<h2>Prediction: ${result.prediction}</h2>`;
  } catch (err) {
    resultDiv.innerHTML = `<p style="color:red;">❌ Error: Could not get prediction</p>`;
  }
});
