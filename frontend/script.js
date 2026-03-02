function analyze() {
    const query = document.getElementById("query").value;

    fetch("http://127.0.0.1:5000/query", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("output").innerText =
            JSON.stringify(data.scores, null, 2);
        document.querySelector("img").src =
            "similarity.png?" + new Date().getTime();
    });
}
