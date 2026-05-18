from flask import Flask, request, jsonify
from model import model_predict, model_train

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    """
    Endpoint to predict revenue.
    Expected JSON: {'country': 'all', 'year': 2023, 'month': 12, 'test': False}
    """
    if not request.json:
        return jsonify({'error': 'No json provided'}), 400
        
    query = request.json
    country = query.get('country', 'all')
    year = query.get('year', 2023)
    month = query.get('month', 12)
    test = query.get('test', False)
    
    try:
        prediction = model_predict(country, year, month, test=test)
        return jsonify(prediction), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/train', methods=['POST'])
def train():
    """
    Endpoint to train model.
    Expected JSON: {'test': False}
    """
    if not request.json:
        return jsonify({'error': 'No json provided'}), 400
        
    query = request.json
    test = query.get('test', False)
    
    try:
        model_train("data", test=test)
        return jsonify({'status': 'Train successful'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
