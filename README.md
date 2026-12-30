<div align="center">

<img src="https://github.com/labidhafsa.png" width="120" alt="Hafsa">

# LABID HAFSA

### ⚡ First-Year Development Student | Web Development Learner

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&duration=3000&pause=1000&color=A970FF&center=true&vCenter=true&width=500&lines=Learning+Web+Development.;Building+My+First+Projects.;Improving+Every+Day." alt="Typing SVG">

[![GitHub](https://img.shields.io/badge/GitHub-Profile-8A2BE2?style=for-the-badge&logo=github)](https://github.com/labidhafsa)

</div>

---

## 👩‍💻 ABOUT ME

- 🎓 First-year Development Student.
- 💻 Learning Web Development.
- 🌱 Currently learning HTML & CSS.
- 🔧 Exploring Git & GitHub.
- 🚀 Interested in building my first projects.
- ✨ Improving my skills every day.

## 🛠️ TECH STACK

<div align="center">

<img src="https://skillicons.dev/icons?i=html,css,git,github&theme=dark" alt="Tech Stack">

</div>

---

## 🚀 MY PROJECTS

<div align="center">

### 🌐 My First Website

A first web development project.

[![My First Website](https://img.shields.io/badge/Explore-My--First--Website-6C43D9?style=for-the-badge&logo=github)](https://github.com/labidhafsa/My-First-Website)

### 📂 All Repositories

[![Repositories](https://img.shields.io/badge/View-All%20Repositories-8A2BE2?style=for-the-badge&logo=github)](https://github.com/labidhafsa?tab=repositories)

</div>

---
<section style="background:#241044;color:white;padding:20px;border-radius:16px">
  <h2>📊 GitHub Statistics</h2>

  <select id="chartType">
    <option value="language">Languages</option>
    <option value="stars">Project Stars</option>
  </select>

  <div id="chart">Loading...</div>
</section>

<script>
let repos = [];

function drawChart() {
  const type = document.getElementById("chartType").value;
  const chart = document.getElementById("chart");
  const data = {};

  repos.forEach(repo => {
    const name = type === "language"
      ? (repo.language || "Unknown")
      : repo.name;

    data[name] = (data[name] || 0) +
      (type === "language" ? 1 : repo.stargazers_count);
  });

  chart.replaceChildren();

  const max = Math.max(1, ...Object.values(data));

  Object.entries(data)
    .sort((a, b) => b[1] - a[1])
    .forEach(([name, value]) => {
      const label = document.createElement("p");
      label.textContent = `${name} — ${value}`;

      const bar = document.createElement("div");
      bar.style.cssText = `
        height:14px;
        border-radius:8px;
        background:#A970FF;
        width:${value / max * 100}%;
      `;

      chart.append(label, bar);
    });
}

document.getElementById("chartType").onchange = drawChart;

async function loadStats() {
  try {
    for (let page = 1; ; page++) {
      const response = await fetch(
        `https://api.github.com/users/labidhafsa/repos?per_page=100&page=${page}`
      );

      if (!response.ok) throw new Error();
      const batch = await response.json();
      repos.push(...batch);
      if (batch.length < 100) break;
    }

    drawChart();
    if (!repos.length)
      document.getElementById("chart").textContent = "No public repositories yet.";
  } catch {
    document.getElementById("chart").textContent =
      "GitHub data unavailable. Try again later.";
  }
}

loadStats();
</script>

---

### 💜 Thanks for visiting my profile!

</div>

---

<div align="center">

### 💜 Thanks for visiting my profile!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:241044,50:6A35B5,100:17102E&height=120&section=footer" width="100%" alt="Footer">

</div>
