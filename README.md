# Portfolio Website - Birendra Kumar Chaudhary

A modern, professional, and responsive portfolio website for Birendra Kumar Chaudhary - Project Manager | System & Cloud Administrator.

![Portfolio Preview](https://via.placeholder.com/1200x600/1a365d/ffffff?text=Portfolio+Website)

## Features

### ✨ Premium Design
- Clean and modern UI with glassmorphism effects
- Dark & Light mode toggle
- Professional color theme (Navy Blue, White, Grey)
- Smooth animations and transitions
- Fully responsive (Mobile, Tablet, Desktop)

### 📋 Sections Included
1. **Home Section** - Hero banner with professional headline and CTA buttons
2. **About Section** - Professional summary and key features
3. **Skills Section** - Categorized skills with animated progress bars
4. **Services Section** - IT services offered with hover effects
5. **Experience Section** - Timeline layout with achievements
6. **Projects Section** - Project cards with hover effects
7. **Clients Section** - 100+ clients served with testimonials
8. **Certifications Section** - Professional certifications
9. **Contact Section** - Contact form and social links
10. **Footer** - Navigation and contact info

### 🚀 Functional Features
- Smooth scrolling navigation
- Sticky navbar with scroll effects
- Scroll animations (fade-in, slide-in)
- Animated counters (3+ Years, 100+ Clients)
- Theme toggle (Dark/Light mode)
- Mobile responsive menu
- Contact form with Django backend
- Preloader animation

## Project Structure

```
sanu_portfolio_2.0/
├── manage.py                 # Django management script
├── README.md                 # This file
├── portfolio_project/       # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   └── urls.py
├── portfolio/               # Django app
│   ├── __init__.py
│   ├── apps.py
│   ├── urls.py
│   └── views.py
├── templates/
│   └── portfolio/
│       └── index.html       # Main template
└── static/
    ├── css/
    │   └── styles.css       # Custom styles
    ├── js/
    │   └── script.js        # JavaScript functionality
    └── images/              # Image assets (place your images here)
```

## Django Setup & Installation

### Prerequisites
- Python 3.8+
- Django 4.0+
- pip

### Installation Steps

1. **Install Django:**
   ```bash
   pip install django
   ```

2. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

3. **Create superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

4. **Run development server:**
   ```bash
   python manage.py runserver
   ```

5. **Open browser:**
   Navigate to `http://127.0.0.1:8000/`

## Customization

### 1. Update Personal Information
Edit `templates/portfolio/index.html` and replace:
- Name: "Birendra Kumar Chaudhary"
- Title: "Project Manager | System & Cloud Administrator"
- Contact information (email, phone, location)
- Social media links

### 2. Add Your Photo
Place your images in `static/images/`:
- `profile.jpg` - Hero section profile image
- `about.jpg` - About section image
- `projects/` - Project images

### 3. Update Skills
In `templates/portfolio/index.html`, modify the skill percentages:
```html
<div class="skill-progress" data-width="95"></div>
```

### 4. Configure Email (Contact Form)
In `portfolio_project/settings.py`, add:
```python
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
CONTACT_EMAIL = 'your-email@gmail.com'
```

## Deployment

### Local Development
```bash
python manage.py runserver
```

### Production Deployment

#### Option 1: Heroku
1. Install Heroku CLI
2. Create `Procfile`:
   ```
   web: gunicorn portfolio_project.wsgi --log-file -
   ```
3. Create `requirements.txt`
4. Deploy:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

#### Option 2: PythonAnywhere
1. Create account at pythonanywhere.com
2. Upload files via Files tab
3. Open Web tab → Add a new web app
4. Configure WSGI file
5. Reload the app

#### Option 3: Vercel (with Django)
Use `vercel-python` template or convert to a serverless function.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Technologies Used

- **Django 4.0** - Backend framework
- **HTML5** - Semantic markup
- **CSS3** - Styling with CSS Variables
- **JavaScript** - Interactivity and animations
- **Font Awesome** - Icons
- **Google Fonts** - Typography (Poppins)

## License

This project is for personal use. Feel free to use it as a template for your own portfolio.

## Author

**Birendra Kumar Chaudhary**
- Role: Project Manager | System & Cloud Administrator
- Experience: 3+ Years
- Clients: 100+ Worldwide

## Support

If you find this template useful, please give it a ⭐️!

---

*Last Updated: 2024*
