# portfolio_templates.py

TEMPLATES = {
    "glassmorphic": {
        "name": "Glassmorphic Dark Mode",
        "description": "Deep blue and purple background, glossy transparent cards, vibrant glowing borders, and smooth micro-animations.",
        "html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} | Portfolio</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-color: #0b0f19;
            --accent-primary: #6366f1;
            --accent-secondary: #a855f7;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --glass-bg: rgba(30, 41, 59, 0.4);
            --glass-border: rgba(255, 255, 255, 0.08);
            --glow-color: rgba(99, 102, 241, 0.15);
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Outfit', sans-serif;
            scroll-behavior: smooth;
        }}

        body {{
            background: radial-gradient(circle at top right, #1e1b4b, var(--bg-color) 60%);
            color: var(--text-main);
            min-height: 100vh;
            overflow-x: hidden;
            line-height: 1.6;
        }}

        /* Subtle background glow blobs */
        .glow-blob {{
            position: absolute;
            width: 350px;
            height: 350px;
            border-radius: 50%;
            background: var(--accent-primary);
            filter: blur(150px);
            opacity: 0.15;
            z-index: -1;
            pointer-events: none;
        }}
        .blob-1 {{ top: 10%; left: -100px; }}
        .blob-2 {{ bottom: 20%; right: -100px; background: var(--accent-secondary); }}

        header {{
            max-width: 1100px;
            margin: 0 auto;
            padding: 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .logo {{
            font-size: 1.5rem;
            font-weight: 800;
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        nav a {{
            color: var(--text-muted);
            text-decoration: none;
            margin-left: 2rem;
            font-weight: 500;
            transition: color 0.3s ease;
        }}

        nav a:hover {{
            color: var(--text-main);
        }}

        .hero {{
            max-width: 1100px;
            margin: 4rem auto 6rem auto;
            padding: 0 2rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 4rem;
        }}

        @media (max-width: 768px) {{
            .hero {{
                flex-direction: column-reverse;
                text-align: center;
                margin: 2rem auto 4rem auto;
            }}
            header {{
                flex-direction: column;
                gap: 1rem;
            }}
            nav a {{
                margin: 0 1rem;
            }}
        }}

        .hero-content {{
            flex: 1;
        }}

        .hero-title {{
            font-size: 3.5rem;
            font-weight: 800;
            line-height: 1.2;
            margin-bottom: 1.5rem;
        }}

        .hero-title span {{
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .hero-subtitle {{
            font-size: 1.25rem;
            color: var(--text-muted);
            margin-bottom: 2rem;
            max-width: 600px;
        }}

        .hero-avatar {{
            width: 250px;
            height: 250px;
            border-radius: 50%;
            border: 4px solid var(--glass-border);
            padding: 8px;
            background: var(--glass-bg);
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            object-fit: cover;
            animation: float 6s ease-in-out infinite;
        }}

        @keyframes float {{
            0%, 100% {{ transform: translateY(0px); }}
            50% {{ transform: translateY(-12px); }}
        }}

        .btn {{
            display: inline-block;
            padding: 0.8rem 1.8rem;
            border-radius: 50px;
            font-weight: 600;
            text-decoration: none;
            transition: all 0.3s ease;
            cursor: pointer;
        }}

        .btn-primary {{
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            color: white;
            box-shadow: 0 4px 20px rgba(99, 102, 241, 0.3);
        }}

        .btn-primary:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 24px rgba(99, 102, 241, 0.45);
        }}

        .btn-secondary {{
            background: var(--glass-bg);
            border: 1px solid var(--glass-border);
            color: var(--text-main);
            margin-left: 1rem;
        }}

        .btn-secondary:hover {{
            background: rgba(255, 255, 255, 0.05);
            border-color: rgba(255, 255, 255, 0.2);
            transform: translateY(-2px);
        }}

        .section-title {{
            text-align: center;
            font-size: 2.2rem;
            font-weight: 800;
            margin-bottom: 3rem;
            position: relative;
        }}

        .section-title::after {{
            content: '';
            display: block;
            width: 50px;
            height: 4px;
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            margin: 0.8rem auto 0 auto;
            border-radius: 10px;
        }}

        .projects {{
            max-width: 1100px;
            margin: 0 auto 8rem auto;
            padding: 0 2rem;
        }}

        .projects-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
            gap: 2rem;
        }}

        .project-card {{
            background: var(--glass-bg);
            border: 1px solid var(--glass-border);
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
            display: flex;
            flex-direction: column;
        }}

        .project-card:hover {{
            transform: translateY(-6px);
            border-color: rgba(99, 102, 241, 0.4);
            box-shadow: 0 12px 40px var(--glow-color);
        }}

        .project-img-container {{
            width: 100%;
            height: 180px;
            background: #131926;
            overflow: hidden;
            position: relative;
            border-bottom: 1px solid var(--glass-border);
        }}

        .project-img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.5s ease;
        }}

        .project-card:hover .project-img {{
            transform: scale(1.05);
        }}

        .project-img-placeholder {{
            width: 100%;
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 3rem;
            color: var(--glass-border);
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.05), rgba(168, 85, 247, 0.05));
        }}

        .project-content {{
            padding: 1.5rem;
            flex-grow: 1;
            display: flex;
            flex-direction: column;
        }}

        .project-title {{
            font-size: 1.3rem;
            font-weight: 700;
            margin-bottom: 0.75rem;
            color: var(--text-main);
        }}

        .project-desc {{
            font-size: 0.95rem;
            color: var(--text-muted);
            margin-bottom: 1.5rem;
            flex-grow: 1;
        }}

        .project-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 1.5rem;
        }}

        .project-tag {{
            font-size: 0.75rem;
            font-weight: 600;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid var(--glass-border);
            padding: 0.25rem 0.75rem;
            border-radius: 50px;
            color: var(--text-muted);
        }}

        .project-links {{
            display: flex;
            align-items: center;
            gap: 1rem;
            margin-top: auto;
        }}

        .project-link {{
            color: var(--text-main);
            text-decoration: none;
            font-weight: 600;
            font-size: 0.9rem;
            display: flex;
            align-items: center;
            gap: 0.35rem;
            transition: color 0.3s ease;
        }}

        .project-link:hover {{
            color: var(--accent-primary);
        }}

        .project-link svg {{
            width: 16px;
            height: 16px;
            fill: currentColor;
        }}

        footer {{
            max-width: 1100px;
            margin: 0 auto;
            padding: 4rem 2rem 2rem 2rem;
            border-top: 1px solid var(--glass-border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            color: var(--text-muted);
            font-size: 0.9rem;
        }}

        @media (max-width: 600px) {{
            footer {{
                flex-direction: column;
                gap: 1rem;
                text-align: center;
                padding-bottom: 3rem;
            }}
        }}

        .social-links {{
            display: flex;
            gap: 1.5rem;
        }}

        .social-link {{
            color: var(--text-muted);
            transition: color 0.3s ease;
        }}

        .social-link:hover {{
            color: var(--text-main);
        }}
    </style>
</head>
<body>
    <div class="glow-blob blob-1"></div>
    <div class="glow-blob blob-2"></div>

    <header>
        <div class="logo">{logo_text}</div>
        <nav>
            <a href="#projects">Projects</a>
            <a href="https://github.com/{username}" target="_blank">GitHub</a>
        </nav>
    </header>

    <section class="hero">
        <div class="hero-content">
            <h1 class="hero-title">Hi, I'm <span>{name}</span></h1>
            <p class="hero-subtitle">{bio}</p>
            <div style="margin-top: 2rem;">
                <a href="#projects" class="btn btn-primary">View Projects</a>
                <a href="https://github.com/{username}" target="_blank" class="btn btn-secondary">Follow GitHub</a>
            </div>
        </div>
        <div>
            <img src="{avatar_url}" alt="{name}'s Avatar" class="hero-avatar" onerror="this.src='https://github.com/{username}.png'">
        </div>
    </section>

    <section class="projects" id="projects">
        <h2 class="section-title">Featured Work</h2>
        <div class="projects-grid">
            {project_cards}
        </div>
    </section>

    <footer>
        <div>&copy; {year} {name}. All rights reserved.</div>
        <div class="social-links">
            <a href="https://github.com/{username}" target="_blank" class="social-link">GitHub</a>
        </div>
    </footer>
</body>
</html>"""
    },
    "cyberpunk": {
        "name": "Minimalist Cyberpunk",
        "description": "True dark background, vibrant neon green accents, razor-sharp borders, monospace fonts, and a retro-futuristic digital interface look.",
        "html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} | Term_Host</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-color: #050505;
            --accent: #00ff66;
            --text-main: #f0f0f0;
            --text-muted: #888888;
            --border-color: #222222;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Share Tech Mono', monospace;
            scroll-behavior: smooth;
        }}

        body {{
            background-color: var(--bg-color);
            color: var(--text-main);
            min-height: 100vh;
            border: 4px solid var(--accent);
            padding: 1rem;
        }}

        header {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 2rem 0;
            border-bottom: 2px dashed var(--border-color);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .logo {{
            font-size: 1.5rem;
            color: var(--accent);
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 2px;
        }}

        nav a {{
            color: var(--text-main);
            text-decoration: none;
            margin-left: 2rem;
            transition: all 0.2s ease;
            text-transform: uppercase;
        }}

        nav a:hover {{
            color: var(--accent);
            text-shadow: 0 0 8px var(--accent);
        }}

        .hero {{
            max-width: 1000px;
            margin: 4rem auto;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 4rem;
        }}

        @media (max-width: 768px) {{
            .hero {{
                flex-direction: column-reverse;
                text-align: center;
                gap: 2rem;
            }}
            header {{
                flex-direction: column;
                gap: 1rem;
            }}
            nav a {{
                margin: 0 1rem;
            }}
        }}

        .hero-content {{
            flex: 1;
        }}

        .hero-title {{
            font-size: 3rem;
            line-height: 1.1;
            margin-bottom: 1.5rem;
            text-transform: uppercase;
        }}

        .hero-title span {{
            color: var(--accent);
            text-shadow: 0 0 10px rgba(0, 255, 102, 0.4);
        }}

        .hero-subtitle {{
            font-size: 1.1rem;
            color: var(--text-muted);
            margin-bottom: 2rem;
            border-left: 3px solid var(--accent);
            padding-left: 1rem;
        }}

        .hero-avatar {{
            width: 220px;
            height: 220px;
            border: 2px solid var(--accent);
            filter: grayscale(100%) contrast(120%);
            box-shadow: 6px 6px 0px rgba(0, 255, 102, 0.2);
            transition: all 0.3s ease;
        }}

        .hero-avatar:hover {{
            filter: none;
            box-shadow: 10px 10px 0px var(--accent);
        }}

        .btn {{
            display: inline-block;
            padding: 0.6rem 1.5rem;
            border: 1px solid var(--accent);
            color: var(--accent);
            background: transparent;
            font-weight: bold;
            text-transform: uppercase;
            text-decoration: none;
            cursor: pointer;
            transition: all 0.2s ease;
        }}

        .btn:hover {{
            background: var(--accent);
            color: var(--bg-color);
            box-shadow: 0 0 15px var(--accent);
        }}

        .btn-secondary {{
            border-color: var(--text-muted);
            color: var(--text-muted);
            margin-left: 1rem;
        }}

        .btn-secondary:hover {{
            border-color: var(--text-main);
            color: var(--text-main);
            box-shadow: 0 0 15px var(--text-main);
            background: var(--text-main);
            color: var(--bg-color);
        }}

        .section-title {{
            font-size: 2rem;
            text-transform: uppercase;
            margin-bottom: 3rem;
            color: var(--text-main);
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 0.5rem;
        }}

        .section-title span {{
            color: var(--accent);
        }}

        .projects {{
            max-width: 1000px;
            margin: 0 auto 6rem auto;
        }}

        .projects-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 2rem;
        }}

        .project-card {{
            border: 1px solid var(--border-color);
            background: #0d0d0d;
            padding: 1.5rem;
            transition: all 0.2s ease;
            position: relative;
        }}

        .project-card::before {{
            content: '//';
            position: absolute;
            top: 0.5rem;
            right: 0.5rem;
            color: var(--border-color);
            font-size: 0.8rem;
        }}

        .project-card:hover {{
            border-color: var(--accent);
            box-shadow: 4px 4px 0px var(--accent);
        }}

        .project-img-container {{
            width: 100%;
            height: 150px;
            background: #000;
            margin-bottom: 1rem;
            border: 1px solid var(--border-color);
            overflow: hidden;
        }}

        .project-img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            filter: grayscale(100%) brightness(0.8);
            transition: filter 0.3s ease;
        }}

        .project-card:hover .project-img {{
            filter: none;
        }}

        .project-img-placeholder {{
            width: 100%;
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2.5rem;
            color: var(--border-color);
        }}

        .project-title {{
            font-size: 1.4rem;
            color: var(--accent);
            margin-bottom: 0.75rem;
            text-transform: uppercase;
        }}

        .project-desc {{
            font-size: 0.9rem;
            color: var(--text-muted);
            margin-bottom: 1.5rem;
            min-height: 60px;
        }}

        .project-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 1.5rem;
        }}

        .project-tag {{
            font-size: 0.75rem;
            border: 1px solid var(--border-color);
            padding: 0.2rem 0.5rem;
            color: var(--text-muted);
        }}

        .project-card:hover .project-tag {{
            border-color: rgba(0, 255, 102, 0.3);
            color: var(--text-main);
        }}

        .project-links {{
            display: flex;
            gap: 1.5rem;
        }}

        .project-link {{
            color: var(--text-main);
            text-decoration: none;
            font-size: 0.9rem;
            text-transform: uppercase;
            display: flex;
            align-items: center;
            gap: 0.25rem;
        }}

        .project-link:hover {{
            color: var(--accent);
        }}

        footer {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 3rem 0;
            border-top: 2px dashed var(--border-color);
            display: flex;
            justify-content: space-between;
            align-items: center;
            color: var(--text-muted);
            font-size: 0.9rem;
        }}

        @media (max-width: 600px) {{
            footer {{
                flex-direction: column;
                gap: 1rem;
                text-align: center;
            }}
        }}

        .social-link {{
            color: var(--accent);
            text-decoration: none;
        }}

        .social-link:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
    <header>
        <div class="logo">> {logo_text}</div>
        <nav>
            <a href="#projects">PRJ_LIST</a>
            <a href="https://github.com/{username}" target="_blank">GH_HOST</a>
        </nav>
    </header>

    <section class="hero">
        <div class="hero-content">
            <h1 class="hero-title">INIT: <span>{name}</span></h1>
            <p class="hero-subtitle">{bio}</p>
            <div style="margin-top: 2rem;">
                <a href="#projects" class="btn">RUN PROJECTS</a>
                <a href="https://github.com/{username}" target="_blank" class="btn btn-secondary">PING GITHUB</a>
            </div>
        </div>
        <div>
            <img src="{avatar_url}" alt="{name}'s Avatar" class="hero-avatar" onerror="this.src='https://github.com/{username}.png'">
        </div>
    </section>

    <section class="projects" id="projects">
        <h2 class="section-title"><span>//</span> BINARY_ARCHIVE</h2>
        <div class="projects-grid">
            {project_cards}
        </div>
    </section>

    <footer>
        <div>SYSTEM STATUS: ONLINE | &copy; {year} {name}</div>
        <div>
            <a href="https://github.com/{username}" target="_blank" class="social-link">CONNECT@GITHUB</a>
        </div>
    </footer>
</body>
</html>"""
    },
    "clean": {
        "name": "Modern Corporate/Clean",
        "description": "Bright crisp white background, large elegant typography, minimal layouts, refined charcoal grey tones, and absolute premium spacing.",
        "html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} | Developer Portfolio</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Plus+Jakarta+Sans:wght@300;400;500;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-color: #ffffff;
            --text-main: #18181b;
            --text-muted: #52525b;
            --accent: #2563eb;
            --border: #e4e4e7;
            --card-bg: #fafafa;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Plus Jakarta Sans', sans-serif;
            scroll-behavior: smooth;
        }}

        body {{
            background-color: var(--bg-color);
            color: var(--text-main);
            min-height: 100vh;
            line-height: 1.7;
        }}

        header {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 3rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .logo {{
            font-family: 'Playfair Display', serif;
            font-size: 1.6rem;
            font-weight: 600;
            color: var(--text-main);
        }}

        nav a {{
            color: var(--text-muted);
            text-decoration: none;
            margin-left: 2.5rem;
            font-size: 0.95rem;
            font-weight: 500;
            transition: color 0.2s ease;
        }}

        nav a:hover {{
            color: var(--text-main);
        }}

        .hero {{
            max-width: 1000px;
            margin: 5rem auto 7rem auto;
            padding: 0 2rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 4rem;
        }}

        @media (max-width: 768px) {{
            .hero {{
                flex-direction: column-reverse;
                text-align: center;
                margin: 3rem auto;
            }}
            header {{
                flex-direction: column;
                gap: 1.5rem;
                padding: 2rem;
            }}
            nav a {{
                margin: 0 1rem;
            }}
        }}

        .hero-content {{
            flex: 1;
        }}

        .hero-title {{
            font-family: 'Playfair Display', serif;
            font-size: 3.8rem;
            font-weight: 600;
            line-height: 1.15;
            margin-bottom: 1.5rem;
            color: var(--text-main);
        }}

        .hero-title span {{
            font-style: italic;
            font-weight: 400;
            color: var(--accent);
        }}

        .hero-subtitle {{
            font-size: 1.2rem;
            color: var(--text-muted);
            margin-bottom: 2.5rem;
            max-width: 550px;
        }}

        .hero-avatar {{
            width: 240px;
            height: 240px;
            border-radius: 50%;
            object-fit: cover;
            border: 1px solid var(--border);
            padding: 6px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
        }}

        .btn {{
            display: inline-block;
            padding: 0.8rem 2rem;
            border-radius: 4px;
            font-weight: 500;
            text-decoration: none;
            transition: all 0.2s ease;
            cursor: pointer;
            font-size: 0.95rem;
        }}

        .btn-primary {{
            background-color: var(--text-main);
            color: #ffffff;
            border: 1px solid var(--text-main);
        }}

        .btn-primary:hover {{
            background-color: var(--accent);
            border-color: var(--accent);
            transform: translateY(-1px);
        }}

        .btn-secondary {{
            background-color: transparent;
            color: var(--text-muted);
            border: 1px solid var(--border);
            margin-left: 1rem;
        }}

        .btn-secondary:hover {{
            color: var(--text-main);
            border-color: var(--text-main);
            transform: translateY(-1px);
        }}

        .section-title {{
            font-family: 'Playfair Display', serif;
            font-size: 2.4rem;
            font-weight: 600;
            margin-bottom: 3.5rem;
            color: var(--text-main);
        }}

        .projects {{
            max-width: 1000px;
            margin: 0 auto 8rem auto;
            padding: 0 2rem;
        }}

        .projects-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
            gap: 3rem;
        }}

        .project-card {{
            border-radius: 0;
            overflow: hidden;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            display: flex;
            flex-direction: column;
            border-bottom: 2px solid var(--border);
            padding-bottom: 1.5rem;
        }}

        .project-card:hover {{
            transform: translateY(-4px);
        }}

        .project-img-container {{
            width: 100%;
            height: 190px;
            background: var(--card-bg);
            border: 1px solid var(--border);
            overflow: hidden;
            margin-bottom: 1.5rem;
        }}

        .project-img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.4s ease;
        }}

        .project-card:hover .project-img {{
            transform: scale(1.03);
        }}

        .project-img-placeholder {{
            width: 100%;
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 3rem;
            color: #d4d4d8;
        }}

        .project-title {{
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
            color: var(--text-main);
        }}

        .project-desc {{
            font-size: 0.95rem;
            color: var(--text-muted);
            margin-bottom: 1rem;
            flex-grow: 1;
        }}

        .project-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 1.25rem;
        }}

        .project-tag {{
            font-size: 0.75rem;
            font-weight: 500;
            background: var(--card-bg);
            border: 1px solid var(--border);
            padding: 0.15rem 0.6rem;
            color: var(--text-muted);
        }}

        .project-links {{
            display: flex;
            gap: 1.5rem;
            margin-top: auto;
        }}

        .project-link {{
            color: var(--text-main);
            text-decoration: none;
            font-weight: 600;
            font-size: 0.9rem;
            display: flex;
            align-items: center;
            gap: 0.25rem;
            transition: color 0.2s ease;
        }}

        .project-link:hover {{
            color: var(--accent);
        }}

        footer {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 4rem 2rem;
            border-top: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            color: var(--text-muted);
            font-size: 0.9rem;
        }}

        @media (max-width: 600px) {{
            footer {{
                flex-direction: column;
                gap: 1rem;
                text-align: center;
            }}
        }}

        .social-link {{
            color: var(--text-main);
            text-decoration: none;
            font-weight: 500;
        }}

        .social-link:hover {{
            color: var(--accent);
        }}
    </style>
</head>
<body>
    <header>
        <div class="logo">{logo_text}</div>
        <nav>
            <a href="#projects">Projects</a>
            <a href="https://github.com/{username}" target="_blank">GitHub</a>
        </nav>
    </header>

    <section class="hero">
        <div class="hero-content">
            <h1 class="hero-title">Hello, I'm <span>{name}</span></h1>
            <p class="hero-subtitle">{bio}</p>
            <div>
                <a href="#projects" class="btn btn-primary">Selected Projects</a>
                <a href="https://github.com/{username}" target="_blank" class="btn btn-secondary">Get in Touch</a>
            </div>
        </div>
        <div>
            <img src="{avatar_url}" alt="{name}'s Avatar" class="hero-avatar" onerror="this.src='https://github.com/{username}.png'">
        </div>
    </section>

    <section class="projects" id="projects">
        <h2 class="section-title">Projects</h2>
        <div class="projects-grid">
            {project_cards}
        </div>
    </section>

    <footer>
        <div>&copy; {year} {name}. Designed with elegance.</div>
        <div>
            <a href="https://github.com/{username}" target="_blank" class="social-link">GitHub / Profile</a>
        </div>
    </footer>
</body>
</html>"""
    }
}
