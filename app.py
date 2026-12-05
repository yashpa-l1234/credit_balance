<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ANN Prediction Studio</title>
<style>
:root {
    --bg: #0b1020;
    --panel: rgba(20, 29, 53, .88);
    --panel2: #17213b;
    --text: #eef3ff;
    --muted: #a7b4d0;
    --accent: #7c8cff;
    --accent2: #39d6c5;
    --border: rgba(255,255,255,.12);
}
* { box-sizing: border-box; }
body {
    margin: 0; min-height: 100vh; color: var(--text);
    font-family: Inter, ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
    background:
      radial-gradient(circle at 12% 8%, rgba(83,103,255,.25), transparent 32%),
      radial-gradient(circle at 90% 85%, rgba(57,214,197,.14), transparent 30%),
      var(--bg);
}
.wrap { width: min(1080px, 92%); margin: 0 auto; padding: 42px 0 60px; }
.top { display:flex; align-items:center; justify-content:space-between; gap:16px; margin-bottom:34px; }
.brand { display:flex; align-items:center; gap:12px; font-weight:800; letter-spacing:.2px; }
.logo {
    width:44px; height:44px; display:grid; place-items:center; border-radius:14px;
    background:linear-gradient(135deg,var(--accent),var(--accent2)); color:#071020; font-size:22px;
}
.status { color:#9af0d9; border:1px solid rgba(57,214,197,.35); background:rgba(57,214,197,.08);
    border-radius:999px; padding:8px 13px; font-size:12px; font-weight:700; }
.hero { margin-bottom:25px; }
.eyebrow { color:var(--accent2); text-transform:uppercase; letter-spacing:2px; font-size:11px; font-weight:800; }
h1 { font-size:clamp(30px,5vw,48px); line-height:1.08; margin:12px 0; letter-spacing:-1.5px; }
.subtitle { color:var(--muted); line-height:1.7; max-width:680px; margin:0; }
.layout { display:grid; grid-template-columns: minmax(0,1.5fr) minmax(260px,.8fr); gap:20px; align-items:start; }
.card { background:var(--panel); border:1px solid var(--border); border-radius:22px; padding:25px; box-shadow:0 20px 70px rgba(0,0,0,.22); backdrop-filter:blur(14px); }
.card h2 { margin:0 0 7px; font-size:20px; }
.help { color:var(--muted); font-size:13px; line-height:1.6; margin:0 0 22px; }
.fields { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:15px; }
.field label { display:block; color:#cbd5ed; font-size:12px; font-weight:700; margin-bottom:8px; }
.field input {
    width:100%; border:1px solid var(--border); border-radius:11px; padding:13px 12px;
    background:#0d162b; color:var(--text); outline:none; font-size:14px; transition:.2s;
}
.field input:focus { border-color:var(--accent); box-shadow:0 0 0 3px rgba(124,140,255,.14); }
.actions { display:flex; gap:12px; align-items:center; margin-top:22px; flex-wrap:wrap; }
button {
    border:0; border-radius:12px; padding:13px 20px; cursor:pointer; font-weight:800; font-size:14px;
    color:#071020; background:linear-gradient(100deg,var(--accent),var(--accent2)); transition:.2s;
}
button:hover { transform:translateY(-2px); filter:brightness(1.08); }
.note { color:var(--muted); font-size:11px; line-height:1.6; }
.result { margin-top:20px; padding:17px; border-radius:14px; border:1px solid rgba(57,214,197,.3); background:rgba(57,214,197,.08); }
.result strong { display:block; font-size:12px; color:var(--accent2); text-transform:uppercase; letter-spacing:1px; margin-bottom:7px; }
.result .value { font-size:25px; font-weight:800; overflow-wrap:anywhere; }
.error { margin-top:18px; padding:14px; color:#ffd2d2; background:rgba(255,80,80,.1); border:1px solid rgba(255,80,80,.3); border-radius:12px; }
.side-card { background:linear-gradient(150deg,rgba(124,140,255,.16),rgba(57,214,197,.07)); }
.stat { padding:15px 0; border-bottom:1px solid var(--border); }
.stat:last-child { border:0; padding-bottom:0; }
.stat span { display:block; color:var(--muted); font-size:12px; margin-bottom:6px; }
.stat b { font-size:18px; }
.tip { margin-top:18px; color:var(--muted); font-size:12px; line-height:1.7; }
.footer { text-align:center; color:#73809f; font-size:11px; margin-top:30px; }
@media(max-width:760px) {
    .layout { grid-template-columns:1fr; }
    .top { align-items:flex-start; }
    .fields { grid-template-columns:1fr; }
    .card { padding:20px; }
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
