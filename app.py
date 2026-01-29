from flask import Flask, render_template, request, flash, redirect, url_for
from flask_mail import Mail, Message
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'

# Email configuration (optional - configure if you want contact form to send emails)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')

mail = Mail(app)

# Portfolio projects data
projects = [
    {
        'id': 1,
        'title': 'E-Commerce Website',
        'description': 'A full-stack e-commerce platform built with Flask and PostgreSQL featuring user authentication, product catalog, and payment integration.',
        'technologies': ['Flask', 'PostgreSQL', 'Bootstrap', 'Stripe API'],
        'image': 'project1.jpg',
        'github': 'https://github.com/yourusername/ecommerce',
        'demo': 'https://demo-ecommerce.com'
    },
    {
        'id': 2,
        'title': 'Task Management App',
        'description': 'A collaborative task management application with real-time updates, team collaboration features, and deadline tracking.',
        'technologies': ['Python', 'Flask', 'SQLite', 'JavaScript'],
        'image': 'project2.jpg',
        'github': 'https://github.com/yourusername/taskapp',
        'demo': 'https://demo-taskapp.com'
    },
    {
        'id': 3,
        'title': 'Weather Dashboard',
        'description': 'An interactive weather dashboard that displays real-time weather data and forecasts using external APIs with beautiful data visualizations.',
        'technologies': ['Flask', 'API Integration', 'Chart.js', 'Bootstrap'],
        'image': 'project3.jpg',
        'github': 'https://github.com/yourusername/weather',
        'demo': 'https://demo-weather.com'
    }
]

# Skills data
skills = {
    'Programming Languages': ['Python', 'JavaScript', 'HTML/CSS', 'SQL'],
    'Frameworks & Libraries': ['Flask', 'Bootstrap', 'jQuery', 'SQLAlchemy'],
    'Tools & Technologies': ['Git', 'Docker', 'PostgreSQL', 'REST APIs'],
    'Other Skills': ['Responsive Design', 'Problem Solving', 'Team Collaboration', 'Agile/Scrum']
}

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html', skills=skills)

@app.route('/projects')
def projects_page():
    return render_template('projects.html', projects=projects)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        # Basic validation
        if not all([name, email, subject, message]):
            flash('Please fill in all fields.', 'danger')
            return redirect(url_for('contact'))
        
        # Send email (optional - uncomment if you've configured email)
        # try:
        #     msg = Message(subject,
        #                   sender=email,
        #                   recipients=['your-email@example.com'])
        #     msg.body = f"From: {name} ({email})\n\n{message}"
        #     mail.send(msg)
        #     flash('Your message has been sent successfully!', 'success')
        # except Exception as e:
        #     flash('An error occurred. Please try again later.', 'danger')
        
        # For now, just show success message
        flash(f'Thank you {name}! Your message has been received. I will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)
