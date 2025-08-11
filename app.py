import random
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'supersecretkey'

@app.route('/', methods=['GET', 'POST'])
def guess_the_number():
    if 'number' not in session or 'message' not in session:
        session['number'] = random.randint(1, 100)
        session['message'] = 'I am thinking of a number between 1 and 100.'
        session['guessed_correctly'] = False

    if request.method == 'POST':
        if 'play_again' in request.form:
             session.pop('number', None)
             session.pop('message', None)
             session.pop('guessed_correctly', None)
             return redirect(url_for('guess_the_number'))

        guess = request.form.get('guess')
        if not guess or not guess.isdigit():
            session['message'] = 'Please enter a valid number.'
            return redirect(url_for('guess_the_number'))

        guess = int(guess)

        if guess < session['number']:
            session['message'] = 'Too low! Try again.'
        elif guess > session['number']:
            session['message'] = 'Too high! Try again.'
        else:
            session['message'] = f'Congratulations! You guessed the number {session["number"]} correctly!'
            session['guessed_correctly'] = True

    return render_template('index.html', message=session['message'], guessed_correctly=session.get('guessed_correctly', False))

if __name__ == '__main__':
    app.run(debug=True)
