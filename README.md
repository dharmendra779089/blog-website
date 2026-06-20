# 📝 Flask Blog Website

A clean, responsive, and robust blog website built using **Python** and **Flask**. This web application dynamically fetches blog articles from a JSON API and displays them as modern cards. It features an automated offline fallback to ensure the application remains functional even without an internet connection or if the external API endpoint is down.

---

## ✨ Features

- **Dynamic Post Loading:** Dynamically fetches and parses the latest articles from an external JSON API.
- **Fail-Safe Offline Mode:** Gracefully falls back to localized pre-configured posts if the API request times out or returns malformed data.
- **Responsive Layout:** Beautiful typography and card design styled with custom Google Fonts (`Raleway`).
- **Seamless Navigation:** Integrated post-details viewer route with full "Back to Home" navigation support.
- **Error Safety:** Built-in validation and strict `404 Not Found` routing checks to prevent server template crashes.

---

## 🛠️ Tech Stack

- **Backend:** Python 3.x, Flask
- **Networking:** Requests (HTTP Library)
- **Frontend:** Jinja2 Templates, HTML5, Vanilla CSS3

---

## 📂 Directory Structure

```text
├── static/
│   └── css/
│       └── styles.css       # Core styling & responsive card layouts
├── templates/
│   ├── index.html           # Main blog dashboard view
│   └── post.html            # Individual blog article detail view
├── main.py                  # App initialization, dynamic loader, and routes
├── post.py                  # Object-oriented model representing post schema
├── README.md                # Project documentation
└── .gitignore               # Configured to ignore cache & local environment files
```

---

## 🚀 Setup & Installation

### 1. Prerequisites
Ensure you have **Python 3.x** installed. You can verify this by running:
```bash
python --version
```

### 2. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/blog-website.git
cd blog-website
```

### 3. Install Dependencies
Install the required packages (Flask and Requests):
```bash
pip install flask requests
```

### 4. Running the Web Server
Launch the Flask development server:
```bash
python main.py
```

After running, open your web browser and navigate to:
```text
http://127.0.0.1:5000/
```

---

## 🔒 License
This project is open-source and available under the [MIT License](LICENSE).
