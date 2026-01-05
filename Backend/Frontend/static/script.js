async function Compare(){
    const prompt = document.getElementById("prompt").value;
    
    if (!prompt.trim()) {
        alert("Please enter a prompt");
        return;
    }
    
    try {
        const response = await fetch("http://127.0.0.1:8000/compare", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ prompt: prompt })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        document.getElementById("openai").innerText = data.openai;
        document.getElementById("claude").innerText = data.claude;
        document.getElementById("gemini").innerText = data.gemini;
    } catch (error) {
        alert("Error: " + error.message);
        console.error("Error:", error);
    }
}