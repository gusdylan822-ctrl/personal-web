const hour = new Date().getHours();
const imageName = hour >= 6 && hour < 18 ? "day.jpg" : "night.jpg";
const imageUrl = new URL(imageName, document.currentScript.src);
document.body.style.backgroundImage = `url("${imageUrl.href}")`;
document.body.style.color = hour >= 6 && hour < 18 ? "#111111" : "#f5f5f5";
document.body.style.backgroundSize = "cover";
