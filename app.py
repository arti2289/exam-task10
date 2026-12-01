import math
from flask import Flask, request, jsonify

app = Flask(__name__)

COST_PER_TON = 1500.0


def calculate_shipping_cost(weight, cost_per_ton=COST_PER_TON):
    if isinstance(weight, bool) or isinstance(cost_per_ton, bool):
        raise ValueError("Вага та тариф мають бути числами, а не булевим значенням")
    try:
        w = float(weight)
        c = float(cost_per_ton)
    except (TypeError, ValueError):
        raise ValueError("Вага та тариф повинні бути коректними числами")

    if math.isnan(w) or math.isinf(w) or math.isnan(c) or math.isinf(c):
        raise ValueError("Значення не можуть бути NaN або нескінченністю")
    if w <= 0:
        raise ValueError("Вага товару має бути більшою за 0")
    if c <= 0:
        raise ValueError("Вартість транспортування 1 т має бути більшою за 0")

    return round(w * c, 2)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    weight_input = ""
    status_code = 200

    if request.method == "POST":
        weight_input = request.form.get("weight", "")
        try:
            result = calculate_shipping_cost(weight_input)
        except ValueError as e:
            error = str(e)
            status_code = 400

    html = f"""
    <!DOCTYPE html>
    <html lang="uk">
    <head><meta charset="UTF-8"><title>Розрахунок вартості перевезення</title></head>
    <body style="font-family: Arial, sans-serif; max-width: 500px; margin: 40px auto;">
        <h2>Розрахунок вартості перевезення товарів</h2>
        <p><strong>Студент:</strong> Щитов Артем Юрійович</p>
        <p><strong>Тариф за 1 тонну:</strong> {COST_PER_TON} грн</p>
        <form method="POST">
            <label for="weight">Вага товару (тонн):</label><br><br>
            <input type="text" id="weight" name="weight" value="{weight_input}" placeholder="Наприклад, 2.5" required>
            <button type="submit">Розрахувати</button>
        </form>
        {f'<p style="color: green;"><strong>Вартість перевезення:*****  {result} грн</strong></p>' if result is not None else ''}
        {f'<p style="color: red;"><strong>Помилка: {error}</strong></p>' if error else ''}
    </body>
    </html>
    """
    return html, status_code


@app.route("/api/calculate", methods=["GET"])
def api_calculate():
    weight = request.args.get("weight")
    try:
        total = calculate_shipping_cost(weight)
        return jsonify({
            "weight_tons": float(weight),
            "cost_per_ton": COST_PER_TON,
            "total_cost": total
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)