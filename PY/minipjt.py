from flask import Flask, jsonify, request

app = Flask(__name__)

current_light = "RED"

@app.route('/set_light', methods=['POST'])
def set_light():
    global current_light
    data = request.json
    if data['light'] in ['RED', 'YELLOW', 'GREEN']:
        current_light = data['light']
        return jsonify({"status": "success", "light": current_light})
    return jsonify({"status": "error"})

@app.route('/get_light', methods=['GET'])
def get_light():
    return jsonify({"light": current_light})

if __name__ == '__main__':
    app.run(debug=True)