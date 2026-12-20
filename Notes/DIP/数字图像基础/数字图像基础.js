const hour = new Date().getHours();
if (hour >= 6 && hour < 18) {
  document.body.style.backgroundImage = "url('../../../day.jpg')";
  document.body.style.color = "#111111";
} else {
  document.body.style.backgroundImage = "url('../../../night.jpg')";
  document.body.style.color = "#f5f5f5";
}
document.body.style.backgroundSize = "cover";