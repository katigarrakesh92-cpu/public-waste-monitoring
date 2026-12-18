document.addEventListener("DOMContentLoaded", () => {
  const button = document.getElementById("get-location");
  if (!button) return;
  button.addEventListener("click", () => {
    const message = document.getElementById("location-message");
    const lat = document.getElementById("id_latitude");
    const lon = document.getElementById("id_longitude");
    if (!navigator.geolocation) {
      message.textContent = "Geolocation is not supported by this browser.";
      return;
    }
    message.textContent = "Requesting location permission…";
    navigator.geolocation.getCurrentPosition(
      position => {
        lat.value = position.coords.latitude.toFixed(6);
        lon.value = position.coords.longitude.toFixed(6);
        message.textContent = `Location captured: ${lat.value}, ${lon.value}`;
      },
      error => {
        message.textContent = error.code === 1 ? "Location permission was denied. You can enter the location manually." : "Unable to get location. Please enter it manually.";
      },
      { enableHighAccuracy: true, timeout: 10000, maximumAge: 60000 }
    );
  });
});
