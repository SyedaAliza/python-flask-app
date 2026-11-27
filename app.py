from datetime import datetime
from flask import Flask, render_template_string

# Create the Flask application instance
app = Flask(__name__)

# Minimal HTML template with inline CSS for styling
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flask Server Time</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f6f8;
            color: #333;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .card {
            background: #ffffff;
            padding: 2rem 3rem;
            border-radius: 10px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            text-align: center;
        }
        h1 {
            color: #2563eb;
            margin-bottom: 0.5rem;
        }
        .time {
            font-size: 1.25rem;
            font-weight: bold;
            color: #111827;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>Welcome to My Flask App</h1>
        <p>Current server time:</p>
        <p class="time">{{ server_time }}</p>
    </div>
</body>
</html>
"""


@app.route("/")
def home():
    """Render the home page with the current server time."""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template_string(HTML_TEMPLATE, server_time=current_time)


@app.route("/health")
def health():
    """Health check endpoint used by Docker or load balancers."""
    return "OK", 200


# Start the server only when this file is run directly
if __name__ == "__main__":
    # 0.0.0.0 makes the app accessible outside the container on port 5000
    app.run(host="0.0.0.0", port=5000)
