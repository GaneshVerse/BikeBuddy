function searchBikes() {

    fetch("http://127.0.0.1:8000/api/bikes/filter/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            budget: document.getElementById("budget").value,
            mileage: document.getElementById("mileage").value,
            emi: document.getElementById("emi").value,
            brand: document.getElementById("brand").value
        })
    })
    .then(res => res.json())
    .then(data => {

        let output = "";

        data.forEach(bike => {
            output += `
                <div class="bike-card">
                    <h3>${bike.name}</h3>
                    <p>Brand: ${bike.brand}</p>
                    <p>Price: ₹${bike.price}</p>
                    <p>Mileage: ${bike.mileage}</p>
                    <p>EMI: ₹${bike.emi}</p>
                </div>
            `;
        });

        document.getElementById("results").innerHTML = output;

    });
}
