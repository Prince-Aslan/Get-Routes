# Get-Routes

The **Route Optimizer App** helps you find the most efficient route for visiting multiple store locations — starting from your address and optionally ending at another destination.
Built with **Streamlit**, it uses geocoding and routing algorithms to calculate and visualize the optimized path on an interactive map.

---

## 🚀 Features

* 📂 Upload a CSV file containing store coordinates (Name, Latitude, Longitude)
* 🏁 Enter a start address and optionally an end address
* 🧭 Automatically computes the optimized route between all points
* 🗺️ Displays the route visually on an interactive map
* 📋 Lists the order of store visits and total travel distance

---

## 📦 Folder Structure

```
📁 project_root/
│
├── app.py                     # Main Streamlit app file
│
├── modules/
│   ├── geocode.py             # Handles address-to-coordinate conversion (geocoding)
│   ├── routing.py             # Handles route optimization and distance calculations
│   └── map_utils.py           # Plots the optimized route on a map
│
├── sample_data.csv            # Example input file (optional)
└── README.md                  # This file
```

---

## 🧾 Input Format

Your uploaded CSV file should have **exactly these columns**:

| Name    | Latitude | Longitude |
| ------- | -------- | --------- |
| Store A | 6.5244   | 3.3792    |
| Store B | 6.4654   | 3.4064    |
| Store C | 6.6000   | 3.3500    |

You can create your own CSV file in Excel or export from any data source with these columns.

---

## ⚙️ Installation

1. **Clone this repository**

   ```bash
   git clone https://github.com/<your-username>/route-optimizer.git
   cd route-optimizer
   ```

2. **Create and activate a virtual environment (recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate    # For macOS/Linux
   venv\Scripts\activate       # For Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Running the App

Run the Streamlit app locally with:

```bash
streamlit run app.py
```

Then open the link displayed in your terminal (usually `http://localhost:8501/`) to use the app.

---

## 🌍 Example Workflow

1. Upload your CSV file containing store coordinates
2. Enter your start and (optional) end address
3. Click **“🚀 Optimize Route”**
4. View your optimized route on the map and in the ordered list

---

## 🧠 Tech Stack

* **Streamlit** – Frontend interface
* **Pandas** – Data handling
* **Folium / Plotly** – Interactive map visualization
* **OSM / Nominatim API** – Geocoding service
* **Google OR-Tools or Distance Matrix APIs** – (Optional) for advanced optimization

---

## ⚠️ Common Issues

If you see:

```
❌ Could not locate the start address. Please try again.
```

It means the **Nominatim API** couldn’t find a match for your input. Try entering a **more specific address**, like:

```
Lekki Phase 1, Lagos, Nigeria
Abesan Estate, Ipaja, Lagos, Nigeria
```

To avoid hitting API limits, use an API key–based geocoder (e.g. Google Maps API) for production use.

---

## 💡 Future Improvements

* Support for multiple route algorithms (e.g., distance, time-based)
* Integration with Google Maps API for improved reliability
* Caching and user authentication
* Export route to Excel, PDF, or Google Maps

---
