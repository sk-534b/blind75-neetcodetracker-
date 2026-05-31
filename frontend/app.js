const API = "http://3.91.30.145:8000"

let allProblems = []
let currentCategory = "All"

async function loadProgress() {
    const res  = await fetch(`${API}/progress`)
    const data = await res.json()
    const pct  = Math.round((data.solved / data.total) * 100)

    document.getElementById("progress-text").textContent =
        `${data.solved} / ${data.total} solved (${pct}%)`
    document.getElementById("bar").style.width = `${pct}%`
}

async function loadProblems() {
    const res      = await fetch(`${API}/problems`)
    allProblems    = await res.json()
    renderProblems()
}

function renderProblems() {
    const list     = document.getElementById("problems-list")
    list.innerHTML = ""

    const filtered = currentCategory === "All"
        ? allProblems
        : allProblems.filter(p => p.category === currentCategory)

    filtered.forEach(p => {
        const card = document.createElement("div")
        card.className = `problem-card ${p.solved ? "solved" : ""}`
        card.innerHTML = `
            <span class="problem-name">${p.id}. ${p.name}</span>
            <span class="problem-category">${p.category}</span>
            <span class="${p.difficulty}">${p.difficulty}</span>
            <button class="${p.solved ? '' : 'unsolved'}" onclick="toggleSolved(${p.id}, ${p.solved})">
                ${p.solved ? "✅ Solved" : "Mark Solved"}
            </button>
        `
        list.appendChild(card)
    })
}

async function toggleSolved(id, currentStatus) {
    await fetch(`${API}/problems/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ solved: currentStatus ? 0 : 1 })
    })
    await loadProgress()
    await loadProblems()
}

function filterCategory(category) {
    currentCategory = category
    document.querySelectorAll(".filters button").forEach(btn => {
        btn.classList.toggle("active", btn.textContent === category)
    })
    renderProblems()
}

loadProgress()
loadProblems()
