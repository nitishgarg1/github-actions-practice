from flask import Flask

#comment1
#comment2
#comment3

# Initialize the Flask application
app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "<h1>Hello, World!</h1><p>Welcome to your simple Flask app.</p>"

# Dynamic route using a URL variable
@app.route("/greet/<name>")
def greet(name):
    return f"<h2>Hello, {name}!</h2>"

# Run the server
if __name__ == "__main__":
    app.run(debug=True)
