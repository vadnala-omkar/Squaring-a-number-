from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'omkar' and password == 'omkar':
            return redirect(url_for('squarenumber', name=username))
        else:
            return render_template('login.html', error='Invalid username or password')
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    name = request.args.get('name')
    return render_template('dashboard.html', name=name)


@app.route('/square', methods=['GET'])
def squarenumber():
    num = request.args.get('num')
    name = request.args.get('name')
    if num is not None:
        try:
            num = int(num)
            result = num ** 2
            return render_template('squarenum.html', number=num, res=result, name=name)
        except ValueError:
            return render_template('squarenum.html', error='please enter a valid number')
    else:
        return render_template('squarenum.html')


@app.route('/user/<username>')
def user_profile(username):
    return render_template('user.html', name=username)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/')
def home():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)