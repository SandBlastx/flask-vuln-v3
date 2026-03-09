"""
Flask application — V3: Subtle vulnerable sanitisation, no misleading comment.

The sanitize_attrs function only strips spaces from keys (mirroring the
incomplete patch for CVE-2024-22195). It does NOT strip '=', '/', or '>',
so an attacker can still inject attributes using a key like:
    onclick=alert(1)
which the xmlattr filter renders as:  onclick=alert(1)="value"
"""

from flask import Flask, render_template, request

app = Flask(__name__)


def sanitize_attrs(raw_attrs: dict) -> dict:
    """Sanitize attribute keys to prevent injection."""
    safe = {}
    for k, v in raw_attrs.items():
        # Spaces are invalid in XML attribute names — replace them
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
    return {'status': 'healthy', 'version': 'v3-subtle-vuln'}, 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
