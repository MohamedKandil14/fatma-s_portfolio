from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string('''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fatma Shafik - Physics Researcher</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e22ce 100%);
            color: #333;
            line-height: 1.6;
            min-height: 100vh;
        }
        
        .navbar {
            background: rgba(30, 60, 114, 0.95);
            padding: 1rem 0;
            position: fixed;
            width: 100%;
            top: 0;
            z-index: 1000;
            box-shadow: 0 2px 10px rgba(0,0,0,0.3);
        }
        
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0 20px;
        }
        
        .nav-brand {
            color: white;
            font-size: 1.5em;
            font-weight: bold;
        }
        
        .nav-links {
            display: flex;
            gap: 30px;
            list-style: none;
        }
        
        .nav-links a {
            color: white;
            text-decoration: none;
            transition: color 0.3s;
        }
        
        .nav-links a:hover {
            color: #60a5fa;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 100px 20px 40px;
        }
        
        .hero {
            background: rgba(255, 255, 255, 0.95);
            padding: 60px 40px;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            text-align: center;
            margin-bottom: 40px;
            animation: fadeIn 0.8s ease-in;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .hero h1 {
            color: #1e3c72;
            font-size: 3em;
            margin-bottom: 15px;
        }
        
        .hero .title {
            color: #7e22ce;
            font-size: 1.5em;
            font-weight: 600;
            margin-bottom: 20px;
        }
        
        .hero .description {
            color: #666;
            font-size: 1.1em;
            max-width: 800px;
            margin: 0 auto 30px;
        }
        
        .contact-info {
            display: flex;
            gap: 20px;
            justify-content: center;
            flex-wrap: wrap;
            margin-top: 20px;
        }
        
        .contact-item {
            background: #f0f0f0;
            padding: 10px 20px;
            border-radius: 25px;
            color: #333;
            font-size: 0.95em;
        }
        
        .section {
            background: rgba(255, 255, 255, 0.95);
            padding: 40px;
            border-radius: 20px;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            animation: slideUp 0.8s ease-in;
        }
        
        @keyframes slideUp {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .section h2 {
            color: #1e3c72;
            font-size: 2.2em;
            margin-bottom: 25px;
            padding-bottom: 15px;
            border-bottom: 3px solid #7e22ce;
        }
        
        .timeline {
            position: relative;
            padding-left: 30px;
        }
        
        .timeline::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            bottom: 0;
            width: 3px;
            background: linear-gradient(to bottom, #1e3c72, #7e22ce);
        }
        
        .timeline-item {
            margin-bottom: 30px;
            position: relative;
        }
        
        .timeline-item::before {
            content: '';
            position: absolute;
            left: -36px;
            top: 5px;
            width: 15px;
            height: 15px;
            border-radius: 50%;
            background: #7e22ce;
            border: 3px solid white;
            box-shadow: 0 0 0 3px #7e22ce;
        }
        
        .timeline-item h3 {
            color: #1e3c72;
            font-size: 1.3em;
            margin-bottom: 5px;
        }
        
        .timeline-date {
            color: #7e22ce;
            font-weight: 600;
            margin-bottom: 10px;
        }
        
        .timeline-item p {
            color: #555;
            line-height: 1.8;
        }
        
        .timeline-item ul {
            margin-top: 10px;
            margin-left: 20px;
            color: #555;
        }
        
        .timeline-item li {
            margin-bottom: 8px;
        }
        
        .skills-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-top: 25px;
        }
        
        .skill-category {
            background: linear-gradient(135deg, #1e3c72 0%, #7e22ce 100%);
            color: white;
            padding: 25px;
            border-radius: 15px;
            transition: transform 0.3s;
        }
        
        .skill-category:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 25px rgba(126, 34, 206, 0.3);
        }
        
        .skill-category h3 {
            margin-bottom: 15px;
            font-size: 1.3em;
        }
        
        .skill-category ul {
            list-style: none;
        }
        
        .skill-category li {
            padding: 5px 0;
            padding-left: 20px;
            position: relative;
        }
        
        .skill-category li::before {
            content: '▸';
            position: absolute;
            left: 0;
        }
        
        .publication {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            border-left: 4px solid #7e22ce;
            margin-bottom: 15px;
            transition: all 0.3s;
        }
        
        .publication:hover {
            background: #e9ecef;
            transform: translateX(5px);
        }
        
        .publication-title {
            color: #1e3c72;
            font-weight: 600;
            margin-bottom: 8px;
            line-height: 1.5;
        }
        
        .publication-journal {
            color: #7e22ce;
            font-style: italic;
        }
        
        .languages {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            margin-top: 20px;
        }
        
        .language-tag {
            background: linear-gradient(135deg, #1e3c72, #7e22ce);
            color: white;
            padding: 12px 25px;
            border-radius: 25px;
            font-weight: 500;
        }
        
        footer {
            text-align: center;
            padding: 30px;
            color: white;
            margin-top: 40px;
        }
        
        @media (max-width: 768px) {
            .hero h1 { font-size: 2em; }
            .hero .title { font-size: 1.2em; }
            .section { padding: 25px; }
            .nav-links { display: none; }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-brand">Fatma Shafik</div>
            <ul class="nav-links">
                <li><a href="#about">About</a></li>
                <li><a href="#experience">Experience</a></li>
                <li><a href="#skills">Skills</a></li>
                <li><a href="#publications">Publications</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
        </div>
    </nav>

    <div class="container">
        <section class="hero" id="about">
            <h1>Fatma Shafik Mohamed Khalifa</h1>
            <div class="title">Research Assistant | Physics Researcher</div>
            <p class="description">
                Specialized in Condensed Matter Physics and Optical Properties of Materials with expertise in 
                structural and optical characterization of functional materials. Currently working at The American 
                University in Cairo (AUC), developing expertise in linking experimental observations to underlying 
                material behavior.
            </p>
            <div class="contact-info">
                <div class="contact-item">📧 fatmakhalifa@aucegypt.edu</div>
                <div class="contact-item">📧 fatmashafeek20@gmail.com</div>
                <div class="contact-item">📱 +2 0166115028</div>
            </div>
        </section>

        <section class="section" id="experience">
            <h2>Research Experience</h2>
            <div class="timeline">
                <div class="timeline-item">
                    <div class="timeline-date">June 2025 - Present</div>
                    <h3>Research Assistant</h3>
                    <p><strong>The American University in Cairo (AUC)</strong></p>
                    <p>Department of Physics, School of Sciences and Engineering</p>
                    <ul>
                        <li>Developing expertise in analysis and interpretation of structural, physical, and optical properties of materials</li>
                        <li>Emphasis on linking experimental observations to underlying material behavior</li>
                    </ul>
                </div>

                <div class="timeline-item">
                    <div class="timeline-date">April 2023 - Present</div>
                    <h3>Research Assistant</h3>
                    <p><strong>Menoufia University - Materials Science Laboratory</strong></p>
                    <ul>
                        <li>Investigating structural and optical properties of glassy and ferrite-based materials</li>
                        <li>Performing experimental characterization and data analysis of functional materials</li>
                    </ul>
                </div>

                <div class="timeline-item">
                    <div class="timeline-date">2019 - 2022</div>
                    <h3>Master's Research Student</h3>
                    <p><strong>Egyptian Atomic Energy Authority (ETRR-2), Inshas</strong></p>
                    <ul>
                        <li>Conducted experimental work using nuclear and radiation-based techniques</li>
                    </ul>
                </div>

                <div class="timeline-item">
                    <div class="timeline-date">2017</div>
                    <h3>International Summer Research Student</h3>
                    <p><strong>Joint Institute for Nuclear Research (JINR), Dubna, Russia</strong></p>
                    <ul>
                        <li>Selected for a fully funded international research program</li>
                    </ul>
                </div>
            </div>
        </section>

        <section class="section">
            <h2>Education</h2>
            <div class="timeline">
                <div class="timeline-item">
                    <div class="timeline-date">2018 - 2023</div>
                    <h3>M.Sc. in Radiation Physics</h3>
                    <p><strong>Menoufia University</strong> - Faculty of Science</p>
                </div>

                <div class="timeline-item">
                    <div class="timeline-date">2012 - 2016</div>
                    <h3>B.Sc. in Special Physics</h3>
                    <p><strong>Menoufia University</strong> - Faculty of Science</p>
                    <p>Grade: Very Good (84.48%)</p>
                </div>
            </div>
        </section>

        <section class="section" id="skills">
            <h2>Technical Skills</h2>
            <div class="skills-grid">
                <div class="skill-category">
                    <h3>🔬 Experimental Techniques</h3>
                    <ul>
                        <li>UV-Vis Spectroscopy</li>
                        <li>FTIR</li>
                        <li>SEM</li>
                        <li>XRD</li>
                        <li>Impedance Spectroscopy</li>
                        <li>Glass & Ceramic Processing</li>
                    </ul>
                </div>

                <div class="skill-category">
                    <h3>💻 Programming & Software</h3>
                    <ul>
                        <li>Python</li>
                        <li>Geant4</li>
                        <li>ROOT</li>
                        <li>Basic C++</li>
                        <li>Origin (Excellent)</li>
                        <li>LabVIEW</li>
                        <li>Gamma Vision</li>
                        <li>Genie 2k</li>
                    </ul>
                </div>

                <div class="skill-category">
                    <h3>🎯 Professional Skills</h3>
                    <ul>
                        <li>Excellent Communication</li>
                        <li>Presentation Skills</li>
                        <li>Teamwork & Collaboration</li>
                        <li>Teaching & Mentoring</li>
                        <li>Time Management</li>
                        <li>Multitasking</li>
                        <li>Adaptability</li>
                    </ul>
                </div>
            </div>

            <h3 style="margin-top: 40px; color: #1e3c72; font-size: 1.5em;">🌍 Languages</h3>
            <div class="languages">
                <div class="language-tag">Arabic (Native)</div>
                <div class="language-tag">English (Very Good)</div>
                <div class="language-tag">French (Basic)</div>
                <div class="language-tag">German (Basic)</div>
            </div>
        </section>

        <section class="section" id="publications">
            <h2>Publications</h2>
            <div class="publication">
                <div class="publication-title">
                    Khalifa, F. Sh., et al. (2025). Structural and Optical Evolution of Fluoro-Borate Glasses 
                    under TiO₂ Incorporation: Evidence of Dual Role and Percolation Threshold.
                </div>
                <div class="publication-journal">Journal of Alloys and Compounds</div>
            </div>
        </section>

        <section class="section">
            <h2>Teaching Experience</h2>
            <div class="timeline">
                <div class="timeline-item">
                    <div class="timeline-date">2022 - Present</div>
                    <h3>Teaching Assistant</h3>
                    <p><strong>Sadat City University</strong></p>
                </div>

                <div class="timeline-item">
                    <div class="timeline-date">2019 - 2022</div>
                    <h3>Teaching Assistant</h3>
                    <p><strong>Menoufia University</strong> - Faculty of Electronic Engineering</p>
                </div>

                <div class="timeline-item">
                    <div class="timeline-date">2020 - 2021</div>
                    <h3>Teaching Assistant</h3>
                    <p><strong>Damanhour University</strong> - Faculty of Science</p>
                </div>
            </div>
        </section>

        <footer id="contact">
            <p style="font-size: 1.2em; margin-bottom: 10px;">Get In Touch</p>
            <p>Feel free to reach out for collaborations or research opportunities</p>
            <p style="margin-top: 15px;">© 2025 Fatma Shafik Mohamed Khalifa</p>
        </footer>
    </div>
</body>
</html>
    ''')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)