import os
import pickle
import numpy as np
from flask import Flask, render_template_string, request

MODEL_PATH = os.environ.get("MODEL_PATH", "ANN.pkl")
NUM_FEATURES = 10

app = Flask(__name__)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>ANN Predictor</title>
  <style>
    :root {
      --bg: #0f172a;
      --card: #1e293b;
      --card-border: #334155;
      --text: #f8fafc;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --accent-hover: #0284c7;
      --success: #22c55e;
      --warn: #f59e0b;
      --danger: #ef4444;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: radial-gradient(circle at top, #172554 0%, var(--bg) 55%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 24px;
    }

    .container {
      width: 100%;
      max-width: 720px;
      background: var(--card);
      border: 1px solid var(--card-border);
      border-radius: 16px;
      padding: 32px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
    }

    .header {
      margin-bottom: 24px;
    }

    .badge {
      display: inline-block;
      font-size: 0.75rem;
      font-weight: 600;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      color: var(--accent);
      background: rgba(56, 189, 248, 0.12);
      border: 1px solid rgba(56, 189, 248, 0.3);
      padding: 4px 10px;
      border-radius: 999px;
      margin-bottom: 10px;
    }

    h1 {
      font-size: 1.75rem;
      font-weight: 700;
      margin-bottom: 6px;
    }

    .subtitle {
      color: var(--muted);
      font-size: 0.95rem;
      line-height: 1.5;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 16px;
      margin-bottom: 24px;
    }

    .field {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    label {
      font-size: 0.85rem;
      font-weight: 500;
      color: #cbd5e1;
    }

    input[type="number"] {
      width: 100%;
      padding: 11px 13px;
      border-radius: 10px;
      border: 1px solid var(--card-border);
      background: #0f172a;
      color: var(--text);
      font-size: 0.95rem;
      outline: none;
      transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    input[type="number"]:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.2);
    }

    .actions {
      display: flex;
      gap: 12px;
      align-items: center;
    }

    button {
      flex: 1;
      padding: 13px 18px;
      border: none;
      border-radius: 10px;
      background: var(--accent);
      color: #082f49;
      font-size: 1rem;
      font-weight: 700;
      cursor: pointer;
      transition: background-color 0.15s ease, transform 0.08s ease;
    }

    button:hover {
      background: var(--accent-hover);
      color: #ffffff;
    }

    button:active {
      transform: scale(0.99);
    }

    .btn-secondary {
      flex: 0 0 auto;
      background: transparent;
      color: var(--muted);
      border: 1px solid var(--card-border);
      font-weight: 600;
    }

    .btn-secondary:hover {
      background: rgba(148, 163, 184, 0.1);
      color: var(--text);
    }

    .result {
      margin-top: 24px;
      padding: 20px;
      border-radius: 12px;
      background: #0f172a;
      border: 1px solid var(--card-border);
    }

    .result-title {
      font-size: 0.85rem;
      color: var(--muted);
      margin-bottom: 6px;
    }

    .result-value {
      font-size: 1.5rem;
      font-weight: 700;
      color: var(--success);
      margin-bottom: 4px;
    }

    .result-prob {
      font-size: 0.9rem;
      color: #cbd5e1;
    }

    .error {
      margin-top: 20px;
      padding: 14px 16px;
      border-radius: 10px;
      background: rgba(239, 68, 68, 0.12);
      border: 1px solid rgba(239, 68, 68, 0.4);
      color: #fca5a5;
      font-size: 0.9rem;
    }

    @media (max-width: 760px) {
      .container {
        padding: 22px;
      }

      h1 {
        font-size: 1.45rem;
      }

      .grid {
        grid-template-columns: 1fr;
      }

      .actions {
        flex-direction: column;
      }

      button,
      .btn-secondary {
        width: 100%;
      }
    }
  </style>
</head>
<body>
  <main class="container">
    <div class="header">
      <span class="badge">Keras Sequential · 10 Features</span>
      <h1>ANN Prediction Portal</h1>
      <p class="subtitle">Enter the 10 feature values below to run inference with your trained model.</p>
    </div>

    <form method="POST" id="predict-form">
      <div class="grid">
        {% for i in range(num_features) %}
        <div class="field">
          <label for="f{{ i }}">Feature {{ i + 1 }}</label>
          <input
            type="number"
            step="any"
            id="f{{ i }}"
            name="f{{ i }}"
            value="{{ values[i] if values else '' }}"
            placeholder="0.0"
            required
          />
        </div>
        {% endfor %}
      </div>

      <div class="actions">
        <button type="submit">Predict</button>
        <button type="button" class="btn-secondary" onclick="clearForm()">Clear</button>
      </div>
    </form>

    {% if error %}
    <div class="error">{{ error }}</div>
    {% endif %}

    {% if result is not none %}
    <div class="result">
      <div class="result-title">Prediction Output</div>
      <div class="result-value">Class {{ result }}</div>
      <div class="result-prob">Sigmoid Probability: {{ "%.4f"|format(probability) }}</div>
    </div>
    {% endif %}
  </main>

  <script>
    function clearForm() {
      document.querySelectorAll('#predict-form input[type="number"]').forEach((el) => {
        el.value = '';
      });
    }
  </script>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    values = [""] * NUM_FEATURES
    result = None
    probability = None
    error = None

    if request.method == "POST":
        try:
            parsed = []
            for i in range(NUM_FEATURES):
                raw = request.form.get(f"f{i}", "").strip()
                values[i] = raw
                parsed.append(float(raw))

            x = np.array([parsed], dtype=np.float32)
            pred = model.predict(x, verbose=0)
            probability = float(np.squeeze(pred))
            result = 1 if probability >= 0.5 else 0
        except ValueError:
            error = "Please enter valid numeric values for all 10 features."
        except Exception as exc:
            error = f"Prediction failed: {exc}"

    return render_template_string(
        HTML_TEMPLATE,
        num_features=NUM_FEATURES,
        values=values,
        result=result,
        probability=probability,
        error=error,
    )


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
