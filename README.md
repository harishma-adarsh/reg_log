# 🔐 SecureAuth - Django Registration & Login System

A modern, secure, and beautiful authentication system built with Django **without using forms.py** and with a **custom user model** (not using Django's default User table).

## ✨ Features

- ✅ **Custom User Model** - Uses a custom `CustomUser` model with custom table name `custom_users`
- ✅ **No forms.py** - All form handling done directly with `request.POST`
- ✅ **Secure Password Hashing** - Uses Django's built-in password hashing
- ✅ **Session Management** - Secure session-based authentication
- ✅ **Beautiful UI** - Modern dark theme with glassmorphism and gradients
- ✅ **Responsive Design** - Works perfectly on all devices
- ✅ **Form Validation** - Client and server-side validation
- ✅ **User Dashboard** - Personalized dashboard for logged-in users
- ✅ **Admin Interface** - Custom admin for user management

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Django 5.2+

### Installation

1. **Navigate to the project directory:**
   ```bash
   cd registration_login
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Open your browser and visit:**
   - Home: http://127.0.0.1:8000/
   - Register: http://127.0.0.1:8000/register/
   - Login: http://127.0.0.1:8000/login/
   - Admin: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
registration_login/
├── reg/                          # Main app
│   ├── models.py                 # CustomUser model
│   ├── views.py                  # Views (no forms.py!)
│   ├── urls.py                   # URL patterns
│   ├── admin.py                  # Admin configuration
│   └── templates/
│       └── reg/
│           ├── base.html         # Base template
│           ├── home.html         # Home page
│           ├── register.html     # Registration page
│           ├── login.html        # Login page
│           └── dashboard.html    # User dashboard
├── registration_login/           # Project settings
│   ├── settings.py
│   └── urls.py
└── manage.py
```

## 🎨 Design Features

- **Dark Theme** - Easy on the eyes with a sophisticated dark color scheme
- **Glassmorphism** - Modern frosted glass effect on cards
- **Gradient Accents** - Beautiful gradient colors throughout
- **Smooth Animations** - Hover effects and transitions
- **Auto-dismissing Alerts** - Messages that fade away automatically
- **Responsive Layout** - Mobile-first design approach

## 🔒 Security Features

- Password hashing using Django's `make_password` and `check_password`
- CSRF protection on all forms
- Session-based authentication
- Input validation and sanitization
- SQL injection protection (Django ORM)

## 📝 Custom User Model Fields

- `username` - Unique username
- `email` - Unique email address
- `password` - Hashed password
- `first_name` - First name (optional)
- `last_name` - Last name (optional)
- `phone` - Phone number (optional)
- `date_joined` - Registration timestamp
- `last_login` - Last login timestamp
- `is_active` - Account status

## 🛠️ Key Implementation Details

### No forms.py Approach

Instead of using Django forms, this project handles form data directly:

```python
# In views.py
username = request.POST.get('username', '').strip()
email = request.POST.get('email', '').strip()
password = request.POST.get('password', '')
```

### Custom User Model

The `CustomUser` model is completely independent of Django's default User model:

```python
class CustomUser(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    # ... other fields
    
    class Meta:
        db_table = 'custom_users'  # Custom table name
```

### Manual Password Hashing

```python
# Setting password
user.set_password(raw_password)

# Checking password
user.check_password(raw_password)
```

## 📱 Pages Overview

### Home Page
- Hero section with call-to-action buttons
- Feature cards showcasing system capabilities
- Responsive grid layout

### Registration Page
- Clean form with validation
- Real-time error messages
- Password confirmation
- Preserves form data on error

### Login Page
- Simple username/password form
- Animated welcome icon
- Error handling
- Redirect to dashboard on success

### Dashboard
- Personalized welcome message
- User avatar with initial
- Account statistics
- Detailed user information
- Quick action buttons

## 🎯 Usage

### Register a New User

1. Go to `/register/`
2. Fill in the form (username and email must be unique)
3. Password must be at least 6 characters
4. Click "Create Account"
5. Redirected to login page on success

### Login

1. Go to `/login/`
2. Enter username and password
3. Click "Sign In"
4. Redirected to dashboard on success

### Dashboard

- View your account information
- See registration date and last login
- Access quick actions
- Logout when done

## 🔧 Customization

### Change Color Scheme

Edit the CSS variables in `base.html`:

```css
:root {
    --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --secondary-gradient: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    /* ... more variables */
}
```

### Add More Fields

1. Update `models.py` to add new fields
2. Run `python manage.py makemigrations`
3. Run `python manage.py migrate`
4. Update templates to display new fields

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and use this project for your own purposes!

## 📧 Support

If you have any questions or issues, please open an issue on the repository.

---

**Built with ❤️ using Django**
