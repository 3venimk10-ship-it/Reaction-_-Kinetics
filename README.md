
# 🔬 Reaction Kinetics Explorer

An interactive educational web application for exploring **chemical reaction kinetics** through four detailed oxidation studies.

The application is designed to make complex kinetic behavior easier to understand using interactive rate-law calculators, mechanism diagrams, live charts, comparison tools, and plain-language explanations.

---

## ✨ Features

### 🧪 Four Reaction Kinetics Studies

The application currently contains four studies:

1. **Caffeine Oxidation by Permanganate**

   * Alkaline, uncatalyzed
   * Caffeine + permanganate in aqueous NaOH
   * Demonstrates fractional-order substrate behavior.

2. **Ruthenium(III)-Catalyzed Oxidation of Methenamine by Cerium(IV)**

   * Acidic, catalyzed
   * Methenamine + Ce(IV) in H₂SO₄
   * Demonstrates acid inhibition and catalyst effects.

3. **Ruthenium(III)-Catalyzed Oxidation of Hexamine by Diperiodatocuprate(III)**

   * Alkaline, catalyzed
   * Hexamine + DPC in alkaline medium
   * Demonstrates fractional orders and periodate inhibition.

4. **Ruthenium(III)-Catalyzed Oxidation of L-Ascorbic Acid by Periodate**

   * Alkaline, catalyzed
   * Vitamin C + periodate
   * Demonstrates saturation behavior involving both substrate and oxidant.

---

# 🚀 Running the Application

The application is designed to run locally without requiring an internet connection or complicated installation.

## Option 1 — Windows One-Click Launcher

From the project root, double-click:

```text
start_kinetics.bat
```

This launches the local application automatically.

---

## Option 2 — Python Launcher

Open a terminal in the project directory and run:

```bash
python run_kinetics.py
```

The launcher starts a local web server and opens the application in your browser.

---

## Option 3 — Run from the Application Folder

Navigate to:

```text
kinetics_app/
```

Then run:

```bash
python run.py
```

---

# 📁 Project Structure

```text
che/
│
├── kinetics_app/
│   │
│   ├── index.html
│   │
│   ├── css/
│   │   └── styles.css
│   │
│   ├── js/
│   │   ├── app.js
│   │   ├── calculator.js
│   │   ├── charts.js
│   │   ├── mechanism.js
│   │   │
│   │   └── data/
│   │       └── studies.js
│   │
│   ├── run.py
│   └── README.md
│
├── run_kinetics.py
├── start_kinetics.bat
│
└── tests/
    ├── test_kinetics_math.py
    └── test_server_assets.py
```

---

# 🧭 Navigating the Application

## Home Page

The home page displays the four available studies.

You can filter studies using:

* **All Studies**
* **Alkaline Medium**
* **Acidic Medium**
* **Catalyzed**
* **Uncatalyzed**

You can also search using:

* Study names
* Reactant names
* Chemical formulas
* Catalyst names
* Reaction media

For example:

```text
caffeine
```

will find the caffeine oxidation study.

Searching:

```text
ruthenium
```

will find studies involving Ru(III).

---

# 🧮 Rate-Law Calculator

Each study contains an interactive calculator.

The calculator allows you to change concentrations and kinetic parameters using either:

* Sliders
* Numeric input fields

The reaction rate is recalculated immediately.

Rates are displayed in:

```text
μM/s
```

and scientific notation.

---

# 📊 Understanding the Calculator

The calculator uses the kinetic rate law specified for each study.

For example, a simplified rate law might have the form:

```text
Rate = k[A][B]
```

Increasing either `[A]` or `[B]` therefore increases the calculated rate.

However, the four studies contain more complicated expressions involving:

* Equilibrium constants
* Catalyst concentration
* Hydroxide concentration
* Hydrogen-ion concentration
* Substrate saturation
* Oxidant saturation
* Inhibitory species

The calculator evaluates the **complete configured expression**, rather than using a simple reaction-order approximation.

---

# 🔬 "What Changed & Why?"

After changing a parameter, the application reports what happened to the reaction rate.

For example:

```text
Rate increased because the oxidant concentration increased.
```

For more complicated cases, the explanation identifies effects such as:

* Increasing catalyst concentration
* Substrate saturation
* Acid inhibition
* Base enhancement
* Periodate inhibition
* Equilibrium effects

This is intended to connect the mathematical rate law with the underlying chemical behavior.

---

# ⚗️ Mechanism Diagrams

Each study includes an interactive mechanism representation.

The diagrams distinguish between:

### Fast Equilibrium

Usually represented using:

```text
K₁
K₂
```

These describe rapid pre-equilibrium or complex-formation steps.

### Rate-Determining Step

Represented using:

```text
k
```

This is the slower step that controls the observed reaction rate.

### Product Formation

Fast product-release or subsequent steps are shown after the rate-determining step.

---

# 📈 Kinetic Charts

Each study provides three live kinetic plots.

Typical plots include:

```text
Rate vs. Oxidant
Rate vs. Substrate
Rate vs. Catalyst / Medium
```

The graphs automatically update when calculator values change.

The current operating point is highlighted so that users can see where their selected conditions lie on the curve.

Hovering over the graph provides a crosshair and numerical information.

---

# 📚 How to Read the Graphs

### Straight-Line Behavior

A nearly straight relationship can indicate approximately first-order behavior over the displayed range.

### Curved / Saturating Behavior

A curve that begins to flatten suggests that increasing the concentration further has a diminishing effect.

This can arise from terms such as:

```text
1 + K[A]
```

in the rate expression.

### Inhibition

If increasing a species causes the rate to decrease, the species may participate in an inhibitory or retarding equilibrium.

---

# 🔄 Changing the Study Data

The main study configuration is stored in:

```text
kinetics_app/js/data/studies.js
```

This is the **primary file to edit when replacing sample data**.

You do not normally need to modify:

```text
app.js
calculator.js
charts.js
mechanism.js
```

when changing experimental values.

---

# 📝 Data-Swapping Workflow

1. Open:

```text
kinetics_app/js/data/studies.js
```

2. Locate the study you want to modify.

3. Change the relevant values.

4. Save the file.

5. Restart or refresh the application.

The calculator and charts will use the updated configuration.

---

# 🧪 What Can Be Changed?

Depending on the study configuration, you can replace:

* Chemical names
* Chemical formulas
* Reaction descriptions
* Medium
* Catalyst
* Oxidant
* Substrate
* Rate constants
* Equilibrium constants
* Concentration ranges
* Default concentrations
* Units
* Preset values
* Reaction-order descriptions
* Mechanism steps
* Educational explanations

---

# ⚠️ Important: Keep the Rate Law Consistent

When replacing experimental data, make sure the numerical parameters correspond to the mathematical expression being evaluated.

For example, if the configured expression contains:

```text
K₁
K₂
k
```

the corresponding values must be supplied in the study configuration.

Do not change a displayed rate-law equation without also updating the calculator implementation if the mathematical structure itself changes.

---

# 🧮 Units

Maintain consistent units throughout a study.

The application ultimately reports reaction rate in:

```text
μM/s
```

where:

```text
1 μM = 10⁻⁶ mol dm⁻³
```

If your source data uses different units, convert them before entering the values into the configuration.

Incorrect unit conversion can produce rates that are numerically wrong even when the mathematical equation is correct.

---

# 🔍 Comparison Matrix

The **Comparison** view allows all four studies to be examined together.

The matrix compares properties such as:

| Property        | Study                             |
| --------------- | --------------------------------- |
| Reaction        | Oxidation system                  |
| Medium          | Acidic / alkaline                 |
| Catalyst        | Present / absent                  |
| Oxidant         | Oxidizing species                 |
| Substrate       | Reacting species                  |
| Catalyst order  | Observed kinetic dependence       |
| Substrate order | Observed kinetic dependence       |
| Oxidant order   | Observed kinetic dependence       |
| Medium effect   | Acid/base dependence              |
| Inhibition      | Retarding species                 |
| Saturation      | Equilibrium/complexation behavior |

---

# 📊 Normalized Substrate Sensitivity

The comparison page also provides a normalized substrate-response graph.

This allows the four studies to be compared even when their absolute rate constants or concentration ranges are different.

The purpose is to visualize:

```text
How strongly does each reaction respond
when substrate concentration changes?
```

---

# 📖 Kinetics Primer

The application includes a built-in glossary covering important concepts.

### Chemical Kinetics

The study of how quickly chemical reactions occur and what factors influence their rates.

### Oxidant

A chemical species that accepts electrons during an oxidation-reduction reaction.

Examples in this application include:

* MnO₄⁻
* Ce(IV)
* Diperiodatocuprate(III)
* IO₄⁻

### Substrate

The reactant whose chemical transformation is being studied.

Examples include:

* Caffeine
* Methenamine
* Hexamine
* L-ascorbic acid

### Catalyst

A substance that provides an alternative reaction pathway and changes the reaction rate without being consumed overall.

Ru(III) is used as a catalyst in three of the four studies.

### Reaction Order

The exponent describing how the rate depends on the concentration of a particular species.

For example:

```text
Rate ∝ [A]¹
```

means first-order dependence on A.

### Rate-Determining Step

The relatively slow step in a mechanism that strongly influences the observed reaction rate.

### Activation Energy

The energy barrier that must be overcome for a reaction to proceed.

---

# 🎛️ Presets

The calculator includes quick experimental presets.

Examples include:

### Standard Lab

Represents ordinary/reference experimental conditions.

### Catalyst Starved

Uses a reduced catalyst concentration to demonstrate catalyst dependence.

### High Acid Inhibited

Demonstrates the effect of increased acidity in systems showing acid retardation.

### High Base Booster

Demonstrates the effect of increased hydroxide concentration in alkaline systems.

These presets are intended for **exploration and teaching**, not as substitutes for experimentally measured conditions.

---

# 🧪 Scientific Interpretation

The application is an educational visualization tool.

The displayed mechanisms and rate laws should be interpreted as the **configured models for the included studies**.

A kinetic rate law describes observed reaction behavior; it does not automatically prove every individual mechanistic step.

For research use, experimental conditions, units, rate constants, equilibrium constants, and mechanistic assignments should be verified against the original experimental source.

---

# 🛠️ Technical Architecture

The application uses a lightweight client-side architecture.

### `index.html`

Contains the main application container and page structure.

### `styles.css`

Controls:

* Layout
* Responsive behavior
* Cards
* Buttons
* Sliders
* Modals
* Glass-style interface elements
* Mobile presentation

### `app.js`

Responsible for:

* Application routing
* Study selection
* Search
* Filtering
* UI interaction
* Navigation

### `calculator.js`

Responsible for:

* Rate-law evaluation
* Input handling
* Unit conversion
* Rate calculations
* Change diagnostics

### `charts.js`

Responsible for:

* Kinetic plots
* Live updates
* Operating-point indicators
* Crosshair interaction
* Tooltips

### `mechanism.js`

Responsible for:

* Mechanism diagrams
* Reaction-step rendering
* Equilibrium/RDS visualization

### `studies.js`

Contains the master study dataset.

This is the main file for changing the application's chemical data.

---

# 🧪 Testing

The project includes two test suites.

## Mathematical Tests

Run:

```bash
python -m pytest tests/test_kinetics_math.py
```

These tests verify:

* Rate-law calculations
* Mathematical relationships
* Expected rate behavior
* Numerical consistency

---

## Server and Asset Tests

Run:

```bash
python -m pytest tests/test_server_assets.py
```

These tests verify:

* Required files exist
* Static assets are available
* Application resources can be served correctly

---

## Run All Tests

From the project root:

```bash
python -m pytest tests/
```

A successful run should report that all tests passed.

---

# 🐍 Requirements

The application is intentionally lightweight.

You need:

* Python 3.x
* A modern web browser

No database is required.

No external web server is required.

No Node.js installation is required unless additional development tooling is introduced later.

---

# 🌐 Browser Compatibility

The application is intended for modern browsers supporting:

* HTML5
* CSS3
* Modern JavaScript
* Canvas/SVG rendering

Recommended browsers include current versions of:

* Google Chrome
* Microsoft Edge
* Mozilla Firefox
* Safari

---

# 🐞 Troubleshooting

## The application does not start

Check that Python is installed:

```bash
python --version
```

If that does not work on Windows, try:

```bash
py --version
```

---

## The page opens but looks incomplete

Check that the complete directory structure is present.

In particular:

```text
css/styles.css
js/app.js
js/calculator.js
js/charts.js
js/mechanism.js
js/data/studies.js
```

must exist.

---

## Changes to `studies.js` are not appearing

Try:

1. Save the file.
2. Restart the local server.
3. Refresh the browser.
4. Perform a hard refresh if the browser is caching files.

---

## Rates look incorrect

Check:

* Concentration units
* Rate constant units
* Equilibrium constant units
* Powers/exponents
* Concentration ranges
* Denominator terms
* Conversion to μM/s

Most numerical problems in a kinetic model are caused by inconsistent units or incorrectly entered constants.

---

# 📦 Replacing the Sample Dataset

The application is intentionally designed so that the **UI and calculation engine can remain unchanged while the chemical dataset is replaced**.

For a new study, provide:

```text
Study name
Category
Oxidant
Substrate
Catalyst
Medium
Rate law
Rate constant(s)
Equilibrium constant(s)
Concentration ranges
Default values
Mechanism steps
Educational description
```

Then add the study to:

```text
js/data/studies.js
```

The same calculator and visualization framework can then be reused.

---

# 🔐 Offline / Privacy

The application is designed to run locally.

When used through the supplied local launcher, the application does not require a remote database or cloud service to perform its calculations.

Experimental data can therefore be explored locally without uploading it to an external service.

---

# 🎓 Intended Audience

The Reaction Kinetics Explorer is suitable for:

* Undergraduate chemistry students
* Engineering chemistry courses
* Physical chemistry demonstrations
* Chemical kinetics teaching
* Laboratory-data visualization
* Self-study
* Classroom demonstrations

It is especially useful for understanding how **rate laws connect mathematical expressions with observable chemical behavior**.

---

# 📌 Scientific Disclaimer

This application is an educational modeling and visualization tool.

Numerical values supplied with the application may be **sample/demo values** unless explicitly identified as experimentally sourced values.

Before using the results for laboratory planning, publication, or research conclusions, independently verify:

* Experimental conditions
* Chemical identities
* Rate constants
* Equilibrium constants
* Units
* Mechanistic assumptions
* Literature sources

The application should not be treated as a replacement for experimental measurement or peer-reviewed chemical literature.

---

# 📜 License

Add the project's chosen license here.

For example:

```text
MIT License
```

if the project is intended to be released under the MIT License.

---

# 👩‍🔬 Quick Start Summary

```text
1. Open the project folder.

2. Run:
   python run_kinetics.py

3. Open the local application in your browser.

4. Choose a reaction study.

5. Adjust concentrations using the sliders.

6. Observe the calculated reaction rate.

7. Explore the mechanism.

8. Inspect the kinetic graphs.

9. Compare the four studies.

10. To replace sample data, edit:
    kinetics_app/js/data/studies.js
```

---

## 💡 Core Idea

The Reaction Kinetics Explorer turns a static chemical rate law into an interactive experiment:

```text
CHANGE A CONCENTRATION
          ↓
    RATE LAW EVALUATION
          ↓
      NEW RATE
          ↓
   GRAPH CHANGES
          ↓
CHEMICAL INTERPRETATION
```

This allows users to explore not only **what the rate is**, but also **why the rate changes**.
