# 🏅 Olympics Analysis App

A comprehensive **Streamlit web application** for analyzing Olympics data spanning from 1896 to 2016. Explore historical trends, visualize medal tallies, and discover insights about athletes, countries, and sporting events through interactive visualizations.

---

## 🚀 Features

### 📊 Medal Tally
- View comprehensive medal counts filtered by year or country
- Interactive tables showing Gold, Silver, and Bronze medals
- Total medal calculations and rankings

### 📈 Overall Analysis
- **Top Performing Countries:** Identify nations with the most medals over time
- **Athlete Highlights:** Discover the most decorated athletes in Olympic history
- **Event Trends:** Analyze participation and medal distribution across different sports
- **Temporal Trends:** Track the evolution of the Olympics over 120+ years

### 🌍 Country-wise Analysis
- Deep dive into individual countries' Olympic journey
- Medal count progression over the years
- Sport-specific performance analysis
- Heatmaps showing performance across different events
- Top athletes by country

### 👤 Athlete Insights
- Age distribution analysis across sports and events
- Performance metrics by gender and age group
- Participation trends over time
- Height and weight distributions for different sports

---

## 🛠️ Technologies Used

- **Python 3.x** – Core programming language
- **Streamlit** – Interactive web app framework
- **Pandas** – Data manipulation and analysis
- **Plotly** – Interactive, publication-quality graphs
- **Matplotlib** – Static, animated, and interactive visualizations
- **Seaborn** – Statistical data visualization
- **NumPy** – Numerical computing

---

## 📦 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone https://github.com/siddhitaacharekar/Olympics-Analysis-App.git
cd Olympics-Analysis-App
```

### Step 2: Create a Virtual Environment (Optional but Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Required Dependencies
```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install packages manually:
```bash
pip install streamlit pandas plotly matplotlib seaborn numpy
```

### Step 4: Prepare the Data Files
Ensure the following CSV files are in the project directory:
- `athlete_events.csv` – Contains athlete and event data
- `noc_regions.csv` – Maps NOC codes to country names

---

## 🎯 Usage

### Run the Application
```bash
streamlit run app.py
```

The app will automatically open in your default web browser at `http://localhost:8501`

### Navigation
Use the sidebar to navigate between different analysis sections:
1. **Medal Tally** – Filter and view medal counts
2. **Overall Analysis** – Explore global Olympic trends
3. **Country-wise Analysis** – Select a country for detailed insights
4. **Athlete-wise Analysis** – Analyze athlete demographics and performance

---

## 📁 Project Structure

```
Olympics-Analysis-App/
│
├── app.py                    # Main Streamlit application
├── helper.py                 # Helper functions for data processing
├── preprocessor.py           # Data preprocessing and cleaning
├── athlete_events.csv        # Main Olympics dataset
├── noc_regions.csv          # Country/NOC mapping
├── requirements.txt         # Python dependencies
└── README.md               # Project documentation
```

---

## 📊 Data Sources

The dataset includes:
- **120+ years** of Olympic history (1896-2016)
- **271,116 rows** of athlete data
- Information on **35 different sports**
- **Summer and Winter Olympics** coverage
- Athlete demographics (age, height, weight, gender)
- Medal outcomes (Gold, Silver, Bronze)

---

## 🎨 Visualizations

The app provides various interactive visualizations:
- 📉 Line charts for temporal trends
- 📊 Bar charts for medal comparisons
- 🔥 Heatmaps for performance matrices
- 📈 Distribution plots for athlete demographics
- 🗺️ Country-wise performance breakdowns

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open a Pull Request**

---

## 🐛 Issues & Feedback

Found a bug or have a suggestion? Please open an issue on GitHub:
[Create an Issue](https://github.com/siddhitaacharekar/Olympics-Analysis-App/issues)

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Siddhita Acharekar**

- GitHub: [@siddhitaacharekar](https://github.com/siddhitaacharekar)
- Project Link: [Olympics-Analysis-App](https://github.com/siddhitaacharekar/Olympics-Analysis-App)

---

## 🙏 Acknowledgments

- Olympics historical dataset from [Kaggle](https://www.kaggle.com/)
- Tutorial reference from YouTube for project guidance
- Streamlit community for excellent documentation and support
- All contributors and users of this application

---

## 🚀 Future Enhancements

- [ ] Add 2020 Tokyo Olympics data
- [ ] Include athlete comparison features
- [ ] Add predictive analytics for future Olympics
- [ ] Implement data export functionality
- [ ] Create downloadable reports
- [ ] Add more interactive filters and drill-down capabilities

---

**⭐ If you found this project useful, please consider giving it a star on GitHub!**
