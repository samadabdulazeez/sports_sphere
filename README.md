# DEO Sports Sphere Dashboard

A comprehensive sports analytics dashboard built with Streamlit that provides detailed performance metrics and analytics for multiple sports categories.

## 🏆 Features

The dashboard supports five different sport categories, each with tailored metrics and visualizations:

### 1. Athlete (Track & Field / Fitness)
- Speed (m/s)
- Reaction time
- Vertical jump height
- Endurance score (VO2 max)
- Strength index (1RM)
- Flexibility score
- Competition ranking
- Training load

### 2. Football
- Goals
- Assists
- Shots on target
- Pass accuracy
- Tackles
- Interceptions
- Expected goals (xG)
- Match rating

### 3. Table Tennis
- Win rate
- Rally length average
- Serve accuracy
- Spin rate
- Shot placement heatmap
- Forehand/backhand success %
- Unforced errors
- Reaction time

### 4. E-Sports
- APM (actions per minute)
- Accuracy %
- K/D ratio (if shooter)
- Win rate
- Strategy score
- Reaction latency (ms)
- Map performance
- Ranking (MMR, Elo)

### 5. Keep Fit Program
- General fitness metrics and tracking

## 📋 Requirements

- Python 3.8 or higher
- Streamlit
- Pandas
- NumPy

## 🚀 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd DEO-Sportsphere
```

2. Install the required packages:
```bash
pip install -r requirements.txt
```

## 🎯 Usage

Run the dashboard using Streamlit:

```bash
streamlit run DEO_dashbaordapp.py
```

The dashboard will open in your default web browser at `http://localhost:8501`

## 📁 Project Structure

```
DEO Sportsphere/
├── DEO_dashbaordapp.py          # Main dashboard application
├── athlete.py                    # Athlete-specific features
├── football.py                   # Football-specific features
├── table_tennis.py               # Table tennis-specific features
├── esport.py                     # E-sports-specific features
├── keep_fit_program.py           # Keep fit program features
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation
```

## 🎨 Features

- **Modular Design**: Each sport category has its own dedicated module for easy maintenance and updates
- **Dynamic Metrics**: Sport-specific metrics that adapt based on the selected category
- **Interactive Visualizations**: Charts and graphs for performance trends and analysis
- **Responsive Layout**: Clean, modern UI with customizable styling
- **Real-time Updates**: Dashboard updates automatically when selections change

## 🔧 Customization

Each sport module can be customized independently:

- Edit `athlete.py` for track & field metrics
- Edit `football.py` for football metrics
- Edit `table_tennis.py` for table tennis metrics
- Edit `esport.py` for e-sports metrics
- Edit `keep_fit_program.py` for fitness program metrics

## 📝 Notes

- The dashboard uses sample data for demonstration purposes
- Replace placeholder data with actual data sources as needed
- Logo image should be placed in the project directory (supports: logo.png, logo.jpg, IMG_1299.PNG, etc.)

## 📄 License

This project is part of the DEO Sports Sphere initiative.

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or support, please contact the DEO Sports Sphere team.

---

**Built with ❤️ using Streamlit**

