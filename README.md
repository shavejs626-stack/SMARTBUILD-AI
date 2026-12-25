# SmartBuild AI
# 🏗️ SmartBuild AI
### AI-Powered Residential & Commercial Building Planning, Space Optimization and Floor Plan Generation System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![AI](https://img.shields.io/badge/AI-Intelligent%20Planning-purple)
![Optimization](https://img.shields.io/badge/Optimization-Constraint%20Based-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Project Overview

**SmartBuild AI** is an AI-powered building planning and floor plan generation system designed to simplify conceptual residential and commercial building design.

The application allows users to enter plot dimensions, building type, number of floors, room requirements, parking preferences and other planning constraints.

Based on the provided information, the system calculates available space, allocates rooms, generates alternative floor plan layouts and evaluates their spatial efficiency.

It combines Python, computational geometry, constraint-based optimization and interactive visualization to provide an intelligent building planning experience.

## 🎯 Project Objectives

- Automate preliminary residential and commercial building layout planning.
- Calculate plot area and available construction space.
- Allocate rooms based on user-defined requirements.
- Generate multiple possible floor plan layouts.
- Optimize room placement and space utilization.
- Detect room overlaps and boundary violations.
- Visualize layouts in 2D and simplified 3D.
- Generate downloadable floor plans and area reports.

## ✨ Key Features

### 1. Plot Information Management
- Custom plot length and width.
- Feet and metre unit support.
- Plot area calculation.
- Road-facing direction.
- Configurable setback requirements.
- Parking and open-space preferences.

### 2. Residential Building Planning

Supports planning requirements for:

- Bedrooms
- Master bedrooms
- Living rooms
- Drawing rooms
- Dining rooms
- Kitchens
- Store rooms
- Toilets and bathrooms
- Staircases
- Balconies
- Parking spaces

### 3. Commercial Building Planning

Supports:

- Retail shops
- Offices
- Reception areas
- Waiting areas
- Conference rooms
- Manager cabins
- Workstations
- Storage rooms
- Washrooms
- Parking spaces

### 4. Multi-Floor Building Planning

- Ground floor planning.
- First floor planning.
- Second floor planning.
- Custom multi-floor configurations.
- Floor-wise room allocation.
- Separate floor plan visualization.

### 5. Intelligent Layout Generation

- Automatic room allocation.
- Geometric room placement.
- Multiple layout alternatives.
- Room boundary validation.
- Overlap detection.
- Space utilization analysis.

### 6. Layout Optimization

Evaluates possible layouts based on:

- Space utilization.
- Room dimensions.
- Room connectivity.
- Accessibility.
- Circulation efficiency.
- User requirements.
- Planning constraints.

### 7. 2D Floor Plan Visualization

- Room boundaries.
- Room names and dimensions.
- Plot boundaries.
- Building boundaries.
- Staircases and parking.
- Floor-wise visualization.
- PNG export.

### 8. 3D Building Visualization

- Simplified 3D building models.
- Floor-wise building representation.
- Room volume visualization.
- Interactive rotation and zoom.

### 9. Reports and Downloads

- Room-wise area reports.
- Floor-wise area calculations.
- Layout evaluation reports.
- Downloadable PNG floor plans.
- PDF project reports.
- Layout configuration exports.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| NumPy | Numerical calculations |
| Pandas | Data processing |
| Matplotlib | 2D floor plan visualization |
| Seaborn | Data visualization |
| Shapely | Computational geometry |
| Google OR-Tools | Constraint-based optimization |
| Scikit-learn | Optional ML recommendations |
| Plotly | Interactive 3D visualization |
| Joblib | Model and object serialization |
| Streamlit | Interactive web dashboard |
| ReportLab | PDF report generation |

## 🧠 System Architecture

```text
                USER INPUT
                    |
                    v
           INPUT VALIDATION
                    |
                    v
          AREA CALCULATION ENGINE
                    |
                    v
          BUILDING PLANNING ENGINE
                    |
                    v
       COMPUTATIONAL GEOMETRY ENGINE
                    |
                    v
        CONSTRAINT OPTIMIZATION
                    |
                    v
          LAYOUT GENERATION
                    |
          +---------+---------+
          |                   |
          v                   v
     2D FLOOR PLAN       3D VISUALIZATION
          |                   |
          +---------+---------+
                    |
                    v
          LAYOUT EVALUATION
                    |
                    v
           REPORT GENERATION
                    |
                    v
           STREAMLIT DASHBOARD
```

## 📂 Project Structure

```text
SmartBuild-AI/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── templates/
│
├── notebooks/
│   ├── 01_environment_setup.ipynb
│   ├── 02_data_preparation.ipynb
│   ├── 03_area_calculation.ipynb
│   ├── 04_layout_generation.ipynb
│   ├── 05_layout_optimization.ipynb
│   ├── 06_2d_visualization.ipynb
│   ├── 07_3d_visualization.ipynb
│   └── 08_evaluation.ipynb
│
├── src/
│   ├── data/
│   ├── engine/
│   ├── planning/
│   ├── optimization/
│   ├── visualization/
│   ├── evaluation/
│   └── utils/
│
├── models/
│
├── reports/
│   ├── figures/
│   ├── generated_plans/
│   └── evaluation/
│
├── tests/
│
├── app.py
├── config.json
├── requirements.txt
├── README.md
└── LICENSE
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/SmartBuild-AI.git
```

### Step 2: Navigate to Project Directory

```bash
cd SmartBuild-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```bash
.venv\Scripts\activate
```

**Mac/Linux:**

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

## 🚀 Development Workflow

The project development follows these steps:

1. Google Colab environment setup.
2. Data preparation and configuration.
3. Plot area calculation engine.
4. Room allocation engine.
5. Residential and commercial planning.
6. Computational geometry implementation.
7. Constraint-based layout optimization.
8. 2D floor plan generation.
9. 3D building visualization.
10. Layout evaluation and validation.
11. Streamlit dashboard development.
12. Testing and deployment.

## 📊 Evaluation Metrics

The generated layouts are evaluated using the following criteria:

| Metric | Description |
|---|---|
| Area Utilization | Percentage of usable area allocated |
| Room Fit Rate | Percentage of rooms fitting valid dimensions |
| Constraint Satisfaction | Compliance with configured planning constraints |
| Overlap Detection | Identification of overlapping rooms |
| Boundary Validation | Detection of rooms outside permitted boundaries |
| Room Connectivity | Evaluation of room accessibility |
| Generation Time | Time required to generate layouts |

Actual evaluation results will be added after implementation and testing.

## 📸 Application Screenshots

Screenshots will be added as development progresses.

Suggested screenshots:

- [ ] Home Dashboard
- [ ] Plot Information Input
- [ ] Residential Building Planner
- [ ] Commercial Building Planner
- [ ] Area Calculation Report
- [ ] Generated 2D Floor Plan
- [ ] 3D Building Visualization
- [ ] Layout Comparison
- [ ] Downloadable PDF Report

## 🌐 Deployment

The application is intended to be deployed using **Streamlit Community Cloud**.

Deployment workflow:

1. Upload the project to GitHub.
2. Connect the GitHub repository to Streamlit Community Cloud.
3. Select `app.py` as the application entry point.
4. Configure the required dependencies.
5. Deploy the application.
6. Share the generated public URL.

**Live Demo:** Coming Soon

## 🔮 Future Improvements

- Advanced architectural layout optimization.
- More complex room geometries.
- Automated door and window placement.
- Improved natural lighting and ventilation analysis.
- Vastu-based planning suggestions.
- Advanced 3D building visualization.
- Mixed-use building planning.
- Layout recommendation using real architectural datasets.
- Material quantity estimation.
- Approximate construction cost estimation.
- CAD-compatible export support.

## ⚠️ Limitations and Disclaimer

SmartBuild AI is intended for preliminary architectural planning, conceptual floor plan generation and space optimization.

Generated layouts are not certified architectural, structural, electrical or plumbing drawings.

Actual construction requires verification by qualified architects and structural engineers.

Local building regulations, setbacks, floor-area limits, fire safety, ventilation and other applicable requirements must be independently verified before construction.

## 👨‍💻 Author

**Project:** SmartBuild AI

**Developer:** YOUR NAME

**GitHub:** [YOUR GITHUB PROFILE](https://github.com/YOUR_USERNAME)

**Project Category:** AI / ML / Computational Geometry / Building Design Automation

## 📄 License

This project is licensed under the MIT License.

See the `LICENSE` file for details.

---

⭐ If you find this project interesting, consider giving it a star on GitHub.

**SmartBuild AI – Turning Plot Dimensions into Intelligent Building Plans.**
