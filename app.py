from flask import Flask, request, jsonify, send_file
import random

app = Flask(__name__)

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    product = data.get('product', 'Your Business')
    
    taglines = [
        f"Experience the future with {product}!",
        f"{product}: Quality you can trust every single day.",
        f"Upgrade your lifestyle with the best {product} in town!",
        f"Smart choice for smart people — Choose {product}."
    ]
    
    selected = random.choice(taglines)
    return jsonify({'tagline': selected})

if __name__ == '__main__':
    app.run(debug=True)
