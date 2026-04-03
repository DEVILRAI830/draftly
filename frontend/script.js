async function generate() {
    const skills = document.getElementById("skills").value;
    const level = document.getElementById("level").value;

    const response = await fetch("http://localhost:8080/api/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ skills, level })
    });

    const data = await response.json();
    document.getElementById("result").innerText = JSON.stringify(data, null, 2);
}

async function loadHistory() {
    const response = await fetch("http://localhost:8080/api/history");
    const data = await response.json();

    document.getElementById("history").innerText = JSON.stringify(data, null, 2);
}
