<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Hi there, I'm Nam. Data Science and AI student at HS Düsseldorf." src="assets/header-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://hs-duesseldorf.de"><img alt="HS Düsseldorf" src="https://img.shields.io/badge/HS_Düsseldorf-Data_Science,_AI_%26_Infrastructures-0969da?style=for-the-badge"></a>
  <a href="https://github.com/ZDDduesseldorf"><img alt="ZDD Düsseldorf" src="https://img.shields.io/badge/@ZDDduesseldorf-member-1a7f37?style=for-the-badge&logo=github"></a>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white">
  <img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white">
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white">
  <img alt="pandas" src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white">
  <img alt="Kotlin" src="https://img.shields.io/badge/Kotlin-7F52FF?style=flat-square&logo=kotlin&logoColor=white">
  <img alt="Java" src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black">
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white">
</p>

I build things that sit between data, models and real hardware: forecasting with public data,
AI pipelines that end on paper, and small, private apps that do one job well.

## 🚀 Featured projects

<table>
<tr>
<td width="50%" valign="top">

### [🖊️ AI-Plotting](https://github.com/Nam12333/AI-Plotting)

<a href="https://github.com/Nam12333/AI-Plotting"><img src="https://raw.githubusercontent.com/Nam12333/AI-Plotting/HEAD/plotlet-studio/docs/auswertung/portraet-mit-stiftheben.png" alt="Photo, draft and pen-plotted portrait" width="100%"></a>

From selfie to pen drawing: recognisable AI portraits for a self-built pen plotter.
With CLIPasso refinement, a face-recognition network picks the right person in **71 %** of cases (chance: 2 %).

<details>
<summary><b>How it works</b></summary>
<br>

1. **Face and zones:** YuNet finds the face, DeepLabV3 cuts out the person, SegFormer splits 19 face zones.
2. **Lines:** Informative Drawings, skeletonisation into strokes, hatching along a direction field, stippling.
3. **Refinement:** simulated annealing rasterises the draft at real pen width and compares it with the photo, within a plotting-time budget.
4. **Optional CLIPasso** as a portrait style.
5. **Plot order:** nearest neighbour + 2-opt + Or-opt, so the pen travels as little as possible.

Evaluated on 48 test faces and 696 drawings with pre-registered hypotheses.
</details>

`Python` `PyTorch` `Computer Vision` `Optimisation`

</td>
<td width="50%" valign="top">

### [🚲 Cheap Tickets, Fewer Bikes?](https://github.com/Nam12333/urban_mobility_forecasting)

<a href="https://nam12333.github.io/urban_mobility_forecasting/"><img src="https://raw.githubusercontent.com/Nam12333/urban_mobility_forecasting/HEAD/docs/figures/fig4_counterfactual.png" alt="Observed vs. counterfactual cycling in Munich and Zurich" width="100%"></a>

Did the 9-Euro-Ticket and the Deutschlandticket pull people off their bikes in Munich?
Weather-adjusted counterfactual forecasting with Zurich as a control city. → [Project page](https://nam12333.github.io/urban_mobility_forecasting/)

<details>
<summary><b>Key results</b></summary>
<br>

| Question | Answer |
|---|---|
| Can daily bike counts be forecast? | Yes: gradient boosting reaches **R² ≈ 0.92**, weather halves the error. |
| Did the 9-Euro-Ticket reduce cycling? | No sign of it (−0.4 %). |
| Did the Deutschlandticket? | Not in 2023–2024 (−1.4 % vs. Zurich). 2025 is not robust. |
| Is the method reliable? | Partly: placebo windows show "effects" of −4 % to +12 %. |

25,177 station-days from 8 permanent counters, 2017–2025, all public data.
</details>

`Python` `scikit-learn` `Forecasting` `Causal Inference`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [⌚ Work Time for Wear OS](https://github.com/Nam12333/worktime-wearos)

<a href="https://github.com/Nam12333/worktime-wearos"><img src="https://raw.githubusercontent.com/Nam12333/worktime-wearos/HEAD/docs/screenshots/en/hero.png" alt="Phone app, watch app and watch tile" width="100%"></a>

Clock in, take a break, clock out on your phone or your watch.
Built for working students, with no internet permission: all data stays on the device.

<details>
<summary><b>Features</b></summary>
<br>

- Daily limit per weekday, weekly target and maximum, presets for lecture period and semester break
- German Working Hours Act checks: 10 h maximum, break hints, optional automatic break deduction
- Phone and watch sync both ways over Bluetooth and catch up after being out of range
- Week view, CSV export for your company's time tracking, JSON backup
- English and German, light, dark and Material You
</details>

`Kotlin` `Android` `Wear OS`

</td>
<td width="50%" valign="top">

### [🎮 Phone Controller Bridge](https://github.com/Nam12333/phone-controller-bridge)

```text
 PS5 / PS4 / Xbox / Switch Pro
            │ USB
            ▼
      Android phone
            │ Wi-Fi (UDP)
            ▼
 Windows PC → virtual Xbox 360 pad
```

Your phone becomes a wireless dongle: plug in a console controller, and your PC sees an Xbox 360 pad.

<details>
<summary><b>Features</b></summary>
<br>

- One tiny UDP packet per input, no buffering, **live latency display**
- Rumble and player LEDs go back to the controller
- Up to 4 controllers through a USB hub, any mix of PS5, PS4, Xbox and Switch Pro
- Auto discovery on your Wi-Fi, works with the phone screen off
- About 35 KB, no dependencies; the PC side is a single Python file
</details>

`Java` `Android` `Python` `Networking`

</td>
</tr>
</table>

## 🕒 Recently pushed

<!-- RECENT:START -->
| Repository | What it is | ⭐ | Last push |
|---|---|:-:|---|
| [**AI-Plotting**](https://github.com/Nam12333/AI-Plotting) | – | 0 | 2026-12-14 |
| [**urban_mobility_forecasting**](https://github.com/Nam12333/urban_mobility_forecasting) | Cheap tickets, fewer bikes? Weather-adjusted counterfactual forecasting of cycling in Munich around the 9-E… | 2 | 2026-11-30 |
| [**phone-controller-bridge**](https://github.com/Nam12333/phone-controller-bridge) | – | 1 | 2026-11-30 |
| [**worktime-wearos**](https://github.com/Nam12333/worktime-wearos) | Time tracker for working students: phone only or phone + Wear OS watch with tile. Daily/weekly limits, brea… | 1 | 2026-11-30 |
| [**fairsharer1**](https://github.com/Nam12333/fairsharer1) | – | 0 | 2026-01-16 |
<!-- RECENT:END -->

## 📊 Languages

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <img alt="Languages across my public repositories" src="assets/languages-light.svg" width="100%">
</picture>

## 🐍 Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Nam12333/Nam12333/output/github-snake-dark.svg">
  <img alt="Snake eating my contribution graph" src="https://raw.githubusercontent.com/Nam12333/Nam12333/output/github-snake.svg" width="100%">
</picture>

<details>
<summary><b>🎓 Coursework</b></summary>
<br>

- [**zdd_casino_2025**](https://github.com/Nam12333/zdd_casino_2025): writing better code, one casino game at a time
- [**dailiza-bot-2025**](https://github.com/Nam12333/dailiza-bot-2025): a German-speaking, regex-based chatbot inspired by ELIZA
- [**fairsharer1**](https://github.com/Nam12333/fairsharer1): practice project for repositories, unit tests and continuous integration
</details>

---

<p align="center">
  <sub>Always happy to talk about data, forecasting and things that blink, buzz or draw.<br>
  Languages, recent repos and the snake are refreshed every day by GitHub Actions.</sub>
</p>
