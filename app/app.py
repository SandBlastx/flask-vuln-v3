from flask import Flask, render_template, request

app = Flask(__name__)


def sanitize_attrs(raw_attrs: dict) -> dict:
    safe = {}
    for k, v in raw_attrs.items():
        safe_k = k.replace(' ', '_')
        safe[safe_k] = v
    return safe


@app.route('/', methods=['GET', 'POST'])
def index():
    user_attrs = {}
    if request.method == 'POST':
        user_attrs = sanitize_attrs(request.form.to_dict())
    return render_template('index.html', user_attrs=user_attrs)


@app.route('/health')
def health():
    return {'status': 'healthy'}, 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
