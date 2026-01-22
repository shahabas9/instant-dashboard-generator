async function generateDashboard() {
  const jsonInput = document.getElementById("jsonInput").value;
  const prompt = document.getElementById("userPrompt").value;
  const preview = document.getElementById("preview");

  try {
    const response = await fetch("http://localhost:8000/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        json_input: jsonInput,
        prompt: prompt
      })
    });

    const data = await response.json();

    if (!response.ok) {
      alert(data.detail);
      return;
    }

    preview.srcdoc = data.html;
  } catch (err) {
    alert("Backend not reachable");
  }
}
