from flask import Flask, render_template_string, request, redirect
import sqlite3

app = Flask(__name__)

# ================= DATABASE =================

def init_db():
    conn = sqlite3.connect('portfolio.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        message TEXT
    )
    ''')

    cursor.execute("SELECT COUNT(*) FROM projects")
    count = cursor.fetchone()[0]

    if count == 0:
        projects = [
            ('Smart Campus Helper', 'Smart student management platform'),
            ('Weather App', 'Weather forecasting application'),
            ('Cyber Awareness Website', 'Cyber security awareness project'),
            ('Portfolio Website', 'Personal portfolio website')
        ]

        cursor.executemany(
            "INSERT INTO projects(title, description) VALUES (?, ?)",
            projects
        )

    conn.commit()
    conn.close()

init_db()

# ================= HOME PAGE =================

home_page = '''
<!DOCTYPE html>
<html>
<head>
<title>Portfolio</title>
<style>
*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Arial;
}

body{
background:#eef4ff;
}

nav{
background:white;
padding:20px;
display:flex;
justify-content:center;
gap:25px;
box-shadow:0 2px 10px rgba(0,0,0,0.1);
}

nav a{
text-decoration:none;
color:#4338ca;
font-weight:bold;
}

.hero{
height:90vh;
display:flex;
justify-content:center;
align-items:center;
text-align:center;
background:linear-gradient(135deg,#c7d2fe,#ddd6fe,#fbcfe8);
}

.hero h1{
font-size:65px;
color:#4338ca;
}

.hero p{
font-size:24px;
margin-top:20px;
}

.container{
width:90%;
max-width:1000px;
margin:auto;
padding:60px 0;
}

.card{
background:white;
padding:40px;
border-radius:25px;
box-shadow:0 10px 25px rgba(0,0,0,0.1);
}

.skill,
.project{
padding:20px;
margin:20px 0;
border-radius:18px;
font-size:22px;
font-weight:bold;
}

.skill{
background:linear-gradient(135deg,#bfdbfe,#ddd6fe);
}

.project{
background:linear-gradient(135deg,#fbcfe8,#ddd6fe);
}

input,textarea{
width:100%;
padding:15px;
margin:15px 0;
border-radius:12px;
border:1px solid #ccc;
}

button{
background:#4338ca;
color:white;
border:none;
padding:15px 35px;
border-radius:30px;
cursor:pointer;
}
</style>
</head>
<body>

<nav>
<a href="/">Home</a>
<a href="/about">About</a>
<a href="/skills">Skills</a>
<a href="/projects">Projects</a>
<a href="/contact">Contact</a>
</nav>

<div class="hero">
<div>
<h1>Mukhesh Prasanna Paleru</h1>
<p>Full Stack Developer</p>
</div>
</div>

</body>
</html>
'''

# ================= ABOUT =================

about_page = '''
<!DOCTYPE html>
<html>
<head>
<title>About</title>
<style>
body{background:#eef4ff;font-family:Arial;}
.container{width:90%;max-width:1000px;margin:auto;padding:60px 0;}
.card{background:white;padding:40px;border-radius:25px;box-shadow:0 10px 25px rgba(0,0,0,0.1);} 
nav{background:white;padding:20px;display:flex;justify-content:center;gap:25px;}
nav a{text-decoration:none;color:#4338ca;font-weight:bold;}
</style>
</head>
<body>
<nav>
<a href="/">Home</a>
<a href="/about">About</a>
<a href="/skills">Skills</a>
<a href="/projects">Projects</a>
<a href="/contact">Contact</a>
</nav>
<div class="container">
<div class="card">
<h1>About Me</h1>
<p>Hello, my name is Mukhesh Prasanna Paleru. I am passionate about Full Stack Development and modern technologies.</p>
</div>
</div>
</body>
</html>
'''

# ================= SKILLS =================

skills_page = '''
<!DOCTYPE html>
<html>
<head>
<title>Skills</title>
<style>
body{background:#eef4ff;font-family:Arial;}
.container{width:90%;max-width:1000px;margin:auto;padding:60px 0;}
.card{background:white;padding:40px;border-radius:25px;box-shadow:0 10px 25px rgba(0,0,0,0.1);} 
.skill{padding:20px;margin:20px 0;border-radius:18px;background:linear-gradient(135deg,#bfdbfe,#ddd6fe);font-size:22px;font-weight:bold;}
nav{background:white;padding:20px;display:flex;justify-content:center;gap:25px;}
nav a{text-decoration:none;color:#4338ca;font-weight:bold;}
</style>
</head>
<body>
<nav>
<a href="/">Home</a>
<a href="/about">About</a>
<a href="/skills">Skills</a>
<a href="/projects">Projects</a>
<a href="/contact">Contact</a>
</nav>
<div class="container">
<div class="card">
<h1>Skills</h1>
<div class="skill">HTML</div>
<div class="skill">CSS</div>
<div class="skill">JavaScript</div>
<div class="skill">Python</div>
<div class="skill">Flask</div>
<div class="skill">SQL</div>
</div>
</div>
</body>
</html>
'''

# ================= PROJECTS =================

projects_page = '''
<!DOCTYPE html>
<html>
<head>
<title>Projects</title>
<style>
body{background:#eef4ff;font-family:Arial;}
.container{width:90%;max-width:1000px;margin:auto;padding:60px 0;}
.card{background:white;padding:40px;border-radius:25px;box-shadow:0 10px 25px rgba(0,0,0,0.1);} 
.project{padding:20px;margin:20px 0;border-radius:18px;background:linear-gradient(135deg,#fbcfe8,#ddd6fe);} 
nav{background:white;padding:20px;display:flex;justify-content:center;gap:25px;}
nav a{text-decoration:none;color:#4338ca;font-weight:bold;}
</style>
</head>
<body>
<nav>
<a href="/">Home</a>
<a href="/about">About</a>
<a href="/skills">Skills</a>
<a href="/projects">Projects</a>
<a href="/contact">Contact</a>
</nav>
<div class="container">
<div class="card">
<h1>Projects</h1>
{{ projects_html|safe }}
</div>
</div>
</body>
</html>
'''

# ================= CONTACT =================

contact_page = '''
<!DOCTYPE html>
<html>
<head>
<title>Contact</title>
<style>
body{background:#eef4ff;font-family:Arial;}
.container{width:90%;max-width:1000px;margin:auto;padding:60px 0;}
.card{background:white;padding:40px;border-radius:25px;box-shadow:0 10px 25px rgba(0,0,0,0.1);} 
nav{background:white;padding:20px;display:flex;justify-content:center;gap:25px;}
nav a{text-decoration:none;color:#4338ca;font-weight:bold;}
input,textarea{width:100%;padding:15px;margin:15px 0;border-radius:12px;border:1px solid #ccc;}
button{background:#4338ca;color:white;border:none;padding:15px 35px;border-radius:30px;cursor:pointer;}
</style>
</head>
<body>
<nav>
<a href="/">Home</a>
<a href="/about">About</a>
<a href="/skills">Skills</a>
<a href="/projects">Projects</a>
<a href="/contact">Contact</a>
</nav>
<div class="container">
<div class="card">
<h1>Contact Me</h1>
<form method="POST">
<input type="text" name="name" placeholder="Enter Name" required>
<input type="email" name="email" placeholder="Enter Email" required>
<textarea name="message" rows="5" placeholder="Enter Message" required></textarea>
<button type="submit">Send Message</button>
</form>
</div>
</div>
</body>
</html>
'''

# ================= ROUTES =================

@app.route('/')
def home():
    return render_template_string(home_page)

@app.route('/about')
def about():
    return render_template_string(about_page)

@app.route('/skills')
def skills():
    return render_template_string(skills_page)

@app.route('/projects')
def projects():
    conn = sqlite3.connect('portfolio.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM projects")
    data = cursor.fetchall()

    conn.close()

    projects_html = ''

    for project in data:
        projects_html += f'''
        <div class="project">
        <h2>{project[1]}</h2>
        <p>{project[2]}</p>
        </div>
        '''

    return render_template_string(projects_page, projects_html=projects_html)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        conn = sqlite3.connect('portfolio.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO contacts(name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )

        conn.commit()
        conn.close()

        return redirect('/contact')

    return render_template_string(contact_page)

# ================= RUN APP =================

if __name__ == '__main__':
    app.run(debug=True)