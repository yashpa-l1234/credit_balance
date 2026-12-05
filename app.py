from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
}
</style>
</head>
<body>
<div class="wrap">
    <header class="top">
        <div class="brand"><div class="logo">✦</div><span>ANN Prediction Studio</span></div>
        <div class="status">● MODEL INTERFACE</div>
    </header>

    <section class="hero">
        <div class="eyebrow">Artificial Neural Network</div>
        <h1>Make a prediction<br>with your ANN model.</h1>
        <p class="subtitle">Enter the model's input values below and run a prediction. Use the same feature order and preprocessing that you used while training your model.</p>
    </section>

    <div class="layout">
        <main class="card">
            <h2>Input parameters</h2>
            <p class="help">Enter one numeric value for each feature expected by the model.</p>

            {% if load_error %}
                <div class="error"><b>Model loading failed.</b><br>{{ load_error }}<br><br>Check that ANN.pkl and the compatible TensorFlow/Keras version are included in your deployment.</div>
            {% else %}
            <form method="POST">
                <div class="fields">
                {% for i in range(feature_count) %}
                    <div class="field">
                        <label for="feature_{{ i }}">Feature {{ i + 1 }}</label>
                        <input id="feature_{{ i }}" name="feature_{{ i }}" type="number" step="any"
                               placeholder="Enter value" required
                               value="{{ values[i] if values else '' }}">
                    </div>
                {% endfor %}
                </div>
                <div class="actions">
                    <button type="submit">Run prediction&nbsp; →</button>
                    <span class="note">All fields are required.</span>
                </div>
            </form>
            {% if prediction is not none %}
                <div class="result">
                    <strong>Prediction result</strong>
                    <div class="value">{{ prediction }}</div>
                    {% if probability is not none %}
                    <div class="note">Model output: {{ probability }}</div>
                    {% endif %}
                </div>
            {% endif %}
            {% if error %}<div class="error">{{ error }}</div>{% endif %}
            {% endif %}
        </main>

        <aside class="card side-card">
            <h2>Model overview</h2>
            <p class="help">Your saved ANN model is connected to this prediction interface.</p>
            <div class="stat"><span>Model type</span><b>Artificial Neural Network</b></div>
            <div class="stat"><span>Expected input features</span><b>{{ feature_count if feature_count else 'Unavailable' }}</b></div>
            <div class="stat"><span>Application</span><b>Flask · Python</b></div>
            <p class="tip"><b>Important:</b> Feature 1, Feature 2, etc. are generic labels. Replace them with your real dataset column names. If training used a scaler or encoder, apply that same fitted preprocessing before prediction.</p>
        </aside>
    </div>
    <div class="footer">ANN Prediction Studio · Powered by Flask and TensorFlow</div>
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    probability = None
    error = None
    values = None

    if request.method == "POST" and model is not None:
        try:
            values = []
            for i in range(FEATURE_COUNT):
                raw_value = request.form.get(f"feature_{i}", "").strip()
                if raw_value == "":
                    raise ValueError(f"Please enter a value for Feature {i + 1}.")
                values.append(float(raw_value))

            input_array = np.asarray(values, dtype=np.float32).reshape(1, FEATURE_COUNT)
            output = np.asarray(model.predict(input_array, verbose=0))

            if output.size == 1:
                raw_output = float(output.reshape(-1)[0])
                prediction = f"{raw_output:.6f}"
                probability = f"{raw_output * 100:.2f}%" if 0 <= raw_output <= 1 else None
            else:
                scores = output.reshape(-1)
                predicted_class = int(np.argmax(scores))
                prediction = f"Class {predicted_class}"
                probability = f"{float(scores[predicted_class]) * 100:.2f}%"

        except Exception as exc:
            error = str(exc)

    return render_template_string(
        PAGE,
        feature_count=FEATURE_COUNT,
        prediction=prediction,
        probability=probability,
        error=error,
        values=values,
        load_error=LOAD_ERROR
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=False)
