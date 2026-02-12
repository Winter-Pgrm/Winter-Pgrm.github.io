from flask import Flask, render_template, request, flash, redirect, url_for
from datetime import datetime
app = Flask(__name__)
app.secret_key = 'super-amazing-key'  # Required for flash messages

@app.route('/')
@app.route('/')
def home():
    skills = [ ... ]
    return render_template('index.html', skills=skills, current_year=datetime.now().year)

@app.route('/about')
def about():
    return render_template('about.html', current_year=datetime.now().year)

@app.route('/portfolio')
def portfolio():
    projects = [ ... ]
    return render_template('portfolio.html', projects=projects, current_year=datetime.now().year)

#
@app.context_processor
def inject_current_year():
    return {'current_year': datetime.now().year}

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    if not name or not email or not message:
        flash('Please fill in all fields.', 'error')
    else:
        # In real life: send email here (e.g. via flask-mail or SMTP)
        flash(f"Thanks, {name}! I'll get back to you soon via {email}.", 'success')

    # Redirect back to home (or you can make it go to any page)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)