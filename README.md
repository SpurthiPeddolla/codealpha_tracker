# 📈 Stock Portfolio Tracker

A simple and interactive **Stock Portfolio Tracker** built using **Python**, **Streamlit**, and **Pandas**. This application allows users to enter the quantity of predefined stocks they own, calculates the total investment, displays a portfolio summary, and saves the portfolio as a CSV file.

---

## 📌 Features

- 📊 Displays a list of available stocks and their prices.
- 🔢 Enter the quantity of each stock.
- 💰 Automatically calculates investment for each stock.
- 📋 Displays a portfolio summary in a table.
- 💵 Calculates the total investment value.
- 💾 Save the portfolio as a CSV file.
- 🖥️ Simple and user-friendly Streamlit interface.

---

## 🛠️ Technologies Used

- Python 3.x
- Streamlit
- Pandas

---

## 📂 Project Structure

```
Stock-Portfolio-Tracker/
│── app.py
│── README.md
│── portfolio.csv      (Generated after saving)
```

---

## 📦 Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/your-username/stock-portfolio-tracker.git
```

### Step 2: Navigate to the project directory

```bash
cd stock-portfolio-tracker
```

### Step 3: Install the required libraries

```bash
pip install streamlit pandas
```

or

```bash
python -m pip install streamlit pandas
```

---

## ▶️ Running the Application

Run the following command:

```bash
streamlit run app.py
```

If the above command doesn't work, use:

```bash
python -m streamlit run app.py
```

The application will automatically open in your default web browser.

---

## 📖 How to Use

1. Launch the application.
2. View the list of available stocks and their prices.
3. Enter the quantity for each stock you own.
4. The application automatically calculates:
   - Investment for each stock
   - Total investment
5. Review the portfolio summary.
6. Click **Save Portfolio** to export the portfolio as a CSV file.

---

## 📊 Available Stocks

| Stock Symbol | Price (USD) |
|--------------|------------:|
| AAPL | $180 |
| TSLA | $250 |
| GOOGL | $150 |
| AMZN | $140 |
| MSFT | $420 |

---

## 📸 Sample Output

### Available Stocks

| Stock | Price ($) |
|--------|----------:|
| AAPL | 180 |
| TSLA | 250 |
| GOOGL | 150 |
| AMZN | 140 |
| MSFT | 420 |

### Portfolio Summary

| Stock | Price ($) | Quantity | Investment ($) |
|--------|----------:|---------:|---------------:|
| AAPL | 180 | 5 | 900 |
| TSLA | 250 | 2 | 500 |
| GOOGL | 150 | 3 | 450 |
| AMZN | 140 | 1 | 140 |
| MSFT | 420 | 2 | 840 |

**Total Investment = $2830.00**

---

## 💾 Output

When you click **Save Portfolio**, a file named **portfolio.csv** is generated in the project directory.

Example:

```csv
Stock,Price ($),Quantity,Investment ($)
AAPL,180,5,900
TSLA,250,2,500
GOOGL,150,3,450
AMZN,140,1,140
MSFT,420,2,840
```

---

## 🚀 Future Enhancements

- 📡 Real-time stock prices using financial APIs
- 📈 Portfolio performance charts
- 💹 Profit/Loss calculation
- 🔐 User authentication
- ☁️ Database integration
- 📤 Export portfolio to Excel or PDF
- 🌙 Dark mode support
- 📱 Responsive mobile interface

---

## 👨‍💻 Author

Developed using **Python**, **Streamlit**, and **Pandas**.

---

## 📄 License

