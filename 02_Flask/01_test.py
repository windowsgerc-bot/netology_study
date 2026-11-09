from flask import Flask
app = Flask(__name__)
@app.route('/')
def index():
    user = {
        'name': 'Gerc',
        'level': 'Junior',
        'skills': ['Python', 'Flask']
    }

    html = f'<h1>Привет, {user["name"]}!</h1>'
    html += f'Твой текущий уровень: <b>{user["level"]}</b>'
    html += f'<p> Твои навыки: <b>{", ".join(user["skills"])}</b>'

    return html

if __name__ == '__main__':
    app.run(debug=True)
