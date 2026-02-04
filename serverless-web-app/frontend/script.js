function callLambda() {
    const name = document.getElementById("name").value;

    fetch("https://0xn2iqstnb.execute-api.us-east-1.amazonaws.com/submit", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username: name })
        })
        .then(res => res.json())
        .then(data => {
            document.getElementById("result").innerText = data.message;
        })
        .catch(err => {
            document.getElementById("result").innerText = "Error calling API";
            console.error(err);
        });
}