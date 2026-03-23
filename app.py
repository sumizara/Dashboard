from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Sample data
data = {
    "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales": [120, 150, 180, 210, 240, 300]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/sales')
def get_sales():
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
