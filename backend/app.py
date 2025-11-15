from flask import Flask, request, jsonify
from flask_cors import CORS
import logging

app = Flask(__name__)
CORS(app)

# Enable logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def calculate(operation, num1, num2):
    """Perform calculation based on operation"""
    try:
        num1 = float(num1)
        num2 = float(num2)
        
        if operation == 'add':
            return num1 + num2, None
        elif operation == 'subtract':
            return num1 - num2, None
        elif operation == 'multiply':
            return num1 * num2, None
        elif operation == 'divide':
            if num2 == 0:
                return None, "Cannot divide by zero"
            return num1 / num2, None
        elif operation == 'power':
            return num1 ** num2, None
        elif operation == 'modulo':
            return num1 % num2, None
        else:
            return None, "Invalid operation"
    except ValueError:
        return None, "Invalid numbers provided"

@app.route('/')
def home():
    """Home endpoint"""
    return jsonify({
        "message": "Calculator Backend API",
        "status": "running",
        "endpoints": {
            "/calculate": "POST - Perform calculations",
            "/health": "GET - Health check"
        }
    })

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "calculator-backend"})

@app.route('/calculate', methods=['POST'])
def calculate_endpoint():
    """Main calculation endpoint"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        operation = data.get('operation')
        num1 = data.get('num1')
        num2 = data.get('num2')
        
        if not all([operation, num1, num2]):
            return jsonify({"error": "Missing required fields: operation, num1, num2"}), 400
        
        logger.info(f"Calculation request: {num1} {operation} {num2}")
        
        result, error = calculate(operation, num1, num2)
        
        if error:
            return jsonify({"error": error}), 400
        
        return jsonify({
            "result": result,
            "operation": operation,
            "num1": num1,
            "num2": num2,
            "expression": f"{num1} {operation} {num2} = {result}"
        })
        
    except Exception as e:
        logger.error(f"Error in calculation endpoint: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=6832, debug=True)