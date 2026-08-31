from flask import Flask, render_template, jsonify

app = Flask(__name__)

# database for candidate votes
votes = {}

@app.route('/')
def home():
    
    return render_template('index.html')

@app.route('/health')
def health():
    return "App is running"

@app.route('/vote/<name>')
def vote(name):
    candidate = name.strip().title()
    votes[candidate] = votes.get(candidate, 0) + 1
    return jsonify({
        "status": "success",
        "message": f"Vote recorded for {candidate}",
        "votes": votes
    })

@app.route('/results')
def results():
    return jsonify(votes)

@app.route('/reset')
def reset():
    global votes
    votes.clear()
    return jsonify({
        "status": "success",
        "message": "All votes have been cleared successfully",
        "votes": votes
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)