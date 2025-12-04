function getWeather() {
    let city = document.getElementById("cityInput").value;

    fetch("/weather", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ city: city })
    })
    .then(res => res.json())
    .then(data => {
        if (data.error) {
            document.getElementById("result").innerHTML =
                `<p style="color:red;">${data.error}</p>`;
            return;
        }

        document.getElementById("result").innerHTML = `
            <h3>${data.city}</h3>
            <img src="https://openweathermap.org/img/wn/${data.icon}@2x.png">
            <p><b>${data.temp}°C</b> - ${data.description}</p>
            <p>Feels Like: ${data.feels_like}°C</p>
            <p>Humidity: ${data.humidity}%</p>
            <p>Wind: ${data.wind} m/s</p>
        `;
    });
}
