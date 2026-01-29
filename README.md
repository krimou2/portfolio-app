# Flask Portfolio Website

A professional, responsive portfolio website built with Flask and Bootstrap 5.

## Features

- **Responsive Design**: Mobile-first design that works on all devices
- **Modern UI**: Clean, professional interface with Bootstrap 5
- **Project Showcase**: Display your work with project cards
- **Contact Form**: Functional contact form with validation
- **About Section**: Skills, experience, and education timeline
- **Smooth Animations**: CSS animations and transitions
- **Easy to Customize**: Simple structure for quick personalization

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Icons**: Font Awesome
- **Fonts**: Google Fonts (Poppins)

## Project Structure

```
portfolio_website/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css      # Custom styles
│   ├── js/
│   │   └── main.js        # Custom JavaScript
│   └── images/            # Your project images
└── templates/
    ├── base.html          # Base template
    ├── home.html          # Home page
    ├── about.html         # About page
    ├── projects.html      # Projects page
    ├── contact.html       # Contact page
    └── 404.html           # Error page
```

## Installation & Setup

### 1. Clone or Download the Project

```bash
# If using git
git clone <your-repo-url>
cd portfolio_website

# Or simply navigate to the folder if you downloaded it
cd portfolio_website
```

### 2. Create a Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The website will be available at `http://127.0.0.1:5000/`

## Customization Guide

### 1. Update Personal Information

In `app.py`, update:
- Your name in the projects list
- Skills data
- Contact information
- Social media links

### 2. Add Your Projects

Edit the `projects` list in `app.py`:

```python
projects = [
    {
        'id': 1,
        'title': 'Your Project Name',
        'description': 'Project description',
        'technologies': ['Tech1', 'Tech2'],
        'image': 'project1.jpg',  # Add image to static/images/
        'github': 'https://github.com/yourusername/project',
        'demo': 'https://your-demo-link.com'
    }
]
```

### 3. Add Project Images

Place your project images in `static/images/` and reference them in the projects list.

### 4. Update About Page

Edit `templates/about.html` to update:
- Your bio
- Work experience
- Education
- Profile information

### 5. Configure Contact Form (Optional)

To enable email functionality:

1. Set up environment variables:
```bash
export EMAIL_USER="your-email@gmail.com"
export EMAIL_PASS="your-app-password"
```

2. Uncomment the email sending code in `app.py` in the contact route

3. For Gmail, you'll need to enable "Less secure app access" or use an App Password

### 6. Customize Colors

Edit `static/css/style.css` to change colors:

```css
:root {
    --primary-color: #0d6efd;  /* Change this */
    --dark-color: #212529;
    --light-color: #f8f9fa;
}
```

### 7. Update Social Links

Edit the footer in `templates/base.html` and the contact page to add your social media links.

## Deployment Options

### Option 1: PythonAnywhere (Free)

1. Create account at pythonanywhere.com
2. Upload your files
3. Set up a web app using Flask
4. Configure WSGI file
5. Reload the web app

### Option 2: Render (Free Tier)

1. Create account at render.com
2. Connect your GitHub repository
3. Create a new Web Service
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `gunicorn app:app`
6. Deploy!

### Option 3: Heroku

1. Create account at heroku.com
2. Install Heroku CLI
3. Create `Procfile`: `web: gunicorn app:app`
4. Add `gunicorn` to requirements.txt
5. Deploy using Git

### Option 4: Railway

1. Create account at railway.app
2. Create new project from GitHub
3. Railway auto-detects Flask
4. Deploy!

## Adding New Pages

1. Create a new route in `app.py`:
```python
@app.route('/newpage')
def new_page():
    return render_template('newpage.html')
```

2. Create the template in `templates/newpage.html` extending `base.html`

3. Add the link to the navigation in `templates/base.html`

## Tips for Success

- **Content First**: Write your bio and gather your project information before customizing
- **Images**: Use high-quality screenshots of your projects (1200x800px recommended)
- **Professional Email**: Set up a professional email for the contact form
- **Domain**: Consider getting a custom domain (yourdomain.com) for a professional touch
- **Analytics**: Add Google Analytics to track visitors (optional)
- **SEO**: Update meta tags in base.html for better search engine visibility

## Troubleshooting

### Port Already in Use
```bash
# Change the port in app.py
app.run(debug=True, port=5001)
```

### Module Not Found Error
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### CSS Not Loading
- Make sure Flask is serving static files correctly
- Clear browser cache (Ctrl+Shift+R or Cmd+Shift+R)
- Check the browser console for errors

## Future Enhancements

- Add a blog section
- Integrate with a CMS for easier content updates
- Add dark mode toggle
- Implement user authentication for an admin panel
- Add project filtering/search functionality
- Integrate with GitHub API to auto-update projects
- Add testimonials section
- Multi-language support

## Credits

- **Flask**: Python web framework
- **Bootstrap 5**: CSS framework
- **Font Awesome**: Icon library
- **Google Fonts**: Poppins font

## License

Feel free to use this template for your own portfolio! No attribution required.

## Support

If you have questions or run into issues:
1. Check the Flask documentation: https://flask.palletsprojects.com/
2. Check Bootstrap documentation: https://getbootstrap.com/
3. Look for solutions on Stack Overflow
4. Review the troubleshooting section above

---

**Good luck with your portfolio! 🚀**
