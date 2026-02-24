from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/count', methods=['POST'])
def count():
    text = request.form.get('text', '')
    
    # Count words
    words = len(text.split()) if text else 0
    
    # Count characters (including spaces)
    characters = len(text)
    
    # Count lines
    lines = len(text.splitlines()) if text else 0
    
    results = {
        'words': words,
        'characters': characters,
        'lines': lines,
        'text': text
    }
    
    return render_template('index.html', results=results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
