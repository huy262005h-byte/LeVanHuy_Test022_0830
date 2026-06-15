from flask import Flask, render_template, request, jsonify
from cipher.railfence import RailFenceCipher

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('railfence.html')

@app.route("/api/railfence/process", methods=["POST"])
def railfence_process():
    try:
        data = request.json
        action = data.get("action")   # 'encrypt' or 'decrypt'
        text = data.get("text", "")
        key = data.get("key")

        if not action or key is None:
            return jsonify({"error": "Thiếu dữ liệu: action hoặc key"}), 400

        key_val = int(key)
        if key_val < 2:
            return jsonify({"error": "Số rails phải >= 2"}), 400

        cipher = RailFenceCipher()

        if action == "encrypt":
            result = cipher.rail_fence_encrypt(text, key_val)
        elif action == "decrypt":
            result = cipher.rail_fence_decrypt(text, key_val)
        else:
            return jsonify({"error": "Action không hợp lệ"}), 400

        return jsonify({"result": result})

    except ValueError as e:
        return jsonify({"error": f"Key phải là số nguyên: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": f"Lỗi xử lý: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
