from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        name = request.form['name']
        feedback = request.form['feedback']

        return f"""
        <h2>Thank You for Your Feedback!</h2>
        <p><b>Name:</b> {name}</p>
        <p><b>Feedback:</b> {feedback}</p>
        """

    return '''
    <html>
    <head>
        <title>Feedback Form</title>
    </head>
    <body>
        <h2>Feedback Form</h2>
        <form method="POST">
            Name:<br>
            <input type="text" name="name" required><br><br>
            Feedback:<br>
            <textarea name="feedback" required></textarea><br><br>
            <input type="submit" value="Submit">
        </form>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
