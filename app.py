from flask import Flask, request, send_file
import subprocess
import uuid
import os

app = Flask(__name__)

@app.route('/convert', methods=['POST'])
def convert():
    file = request.files['file']

    uid = str(uuid.uuid4())

    input_path = f"{uid}.pdf"
    output_prefix = f"{uid}"

    file.save(input_path)

    subprocess.run(['pdftoppm', input_path, output_prefix, '-png'])

    output_file = f"{output_prefix}-1.png"

    return send_file(output_file, mimetype='image/png')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)