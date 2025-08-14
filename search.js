document.addEventListener("DOMContentLoaded", function () {
    const searchButton = document.getElementById("searchButton");
    if (searchButton) {
        searchButton.addEventListener("click", function () {
            const destination = document.querySelector('input[type="text"][placeholder="Destination"]').value.trim();

            if (!destination) {
                alert("Please enter a destination.");
                return;
            }

            console.log("Search Parameter:", { destination });

            const lowerDestination = destination.toLowerCase();

            if (lowerDestination === "pune") {
                window.location.href = "pune.html";
            } else if (lowerDestination === "mumbai") {
                window.location.href = "mumbai.html";
            } else if (lowerDestination === "delhi") {
                window.location.href = "delhi.html";
            } else if (lowerDestination === "bengluru") {
                window.location.href = "bengluru.html";
            } else if (lowerDestination === "hydrabad") {
                window.location.href = "hyderabad.html";
            }else if (lowerDestination === "kolkatta") {
                window.location.href = "Kolkata.html";
            }
             else {
                alert("Destination Not found");
                window.location.href="hotels.html";
        
            }
        });
    }
});
