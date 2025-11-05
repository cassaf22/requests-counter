import logging
from flask import Flask

app = Flask(__name__)

# Configure logging to write to /var/log/requests.log
logging.basicConfig(
    filename='/var/log/requests.log',
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

@app.route('/')
def index():
    logging.info("Page visited")
    return "Hello! This page has been visited."

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
