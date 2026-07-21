const form = document.getElementById("search-form");
const input = document.getElementById("city-input");

const states = {
  idle: document.getElementById("state-idle"),
  loading: document.getElementById("state-loading"),
  error: document.getElementById("state-error"),
  result: document.getElementById("state-result"),
};

function showState(name) {
  Object.entries(states).forEach(([key, el]) => {
    el.classList.toggle("hidden", key !== name);
  });
}

// Classifies a WeatherAPI condition string (e.g. "Patchy rain nearby",
// "Thundery outbreaks possible", "Freezing fog") into one of our theme keys.
// Order matters: check more specific/severe conditions first.
function classifyCondition(text) {
  const t = text.toLowerCase();

  if (t.includes("thunder")) return "thunder";
  if (t.includes("snow") || t.includes("sleet") || t.includes("ice") || t.includes("blizzard")) return "snow";
  if (t.includes("rain") || t.includes("drizzle") || t.includes("shower")) return "rain";
  if (t.includes("mist") || t.includes("fog") || t.includes("haze")) return "mist";
  if (t.includes("cloud") || t.includes("overcast")) return "clouds";
  return "clear";
}

function applyTheme(conditionText) {
  const theme = classifyCondition(conditionText);
  document.documentElement.setAttribute("data-weather", theme);
}

function renderResult(data) {
  applyTheme(data.description);

  document.getElementById("result-city").textContent = data.city;
  document.getElementById("result-temp").textContent = Math.round(data.temperature);
  document.getElementById("result-desc").textContent = data.description;
  document.getElementById("result-feels").textContent = Math.round(data.feels_like);
  document.getElementById("result-humidity").textContent = data.humidity;
  document.getElementById("result-wind").textContent = data.wind_speed;
  document.getElementById("result-pressure").textContent = data.pressure;

  const icon = document.getElementById("result-icon");
  // weatherapi.com returns protocol-relative URLs like "//cdn.weatherapi.com/..."
  icon.src = data.icon.startsWith("//") ? `https:${data.icon}` : data.icon;
  icon.alt = data.description;

  showState("result");
}

async function searchWeather(city) {
  showState("loading");
  try {
    const res = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
    if (!res.ok) throw new Error("not found");
    const data = await res.json();
    renderResult(data);
  } catch (err) {
    document.getElementById("error-message").textContent =
      `Couldn't find "${city}". Try another search.`;
    showState("error");
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const city = input.value.trim();
  if (!city) return;
  searchWeather(city);
});
