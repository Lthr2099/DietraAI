const askBtn = document.getElementById("askBtn");
const questionInput = document.getElementById("question");
const goalSelect = document.getElementById("goal");
const budgetInput = document.getElementById("budget");

const loadingDiv = document.getElementById("loading");
const responseDiv = document.getElementById("response");
const errorDiv = document.getElementById("error");

const llmAnswerP = document.getElementById("llmAnswer");
const explanationsUl = document.getElementById("explanations");

const API_URL = "http://127.0.0.1:8000/rag/ask";

askBtn.addEventListener("click", async () => {
    const question = questionInput.value.trim();
    const goal = goalSelect.value;
    const budget = Number(budgetInput.value);

    errorDiv.classList.add("hidden");
    responseDiv.classList.add("hidden");

    if (!question) {
        errorDiv.textContent = "Please enter a question.";
        errorDiv.classList.remove("hidden");
        return;
    }

    loadingDiv.classList.remove("hidden");

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                goal: goal,
                budget: budget
            })
        });

        if (!response.ok) {
            throw new Error("Backend error");
        }

        const data = await response.json();

        llmAnswerP.textContent = data.llm_answer || "No answer available.";

        explanationsUl.innerHTML = "";
        (data.explanations || []).forEach(line => {
            const li = document.createElement("li");
            li.textContent = line;
            explanationsUl.appendChild(li);
        });

        responseDiv.classList.remove("hidden");
    } catch (err) {
        errorDiv.textContent = "❌ Error contacting backend.";
        errorDiv.classList.remove("hidden");
    } finally {
        loadingDiv.classList.add("hidden");
    }
});

