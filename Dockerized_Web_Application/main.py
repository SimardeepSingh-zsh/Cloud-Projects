import os

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configure SQLAlchemy database connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///myapp.db'  # Change to your database connection string
db = SQLAlchemy(app)

# Define a database model (an example)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)

with app.app_context():
    db.create_all()  # Initialize the database

@app.route('/')
def home():
    return 'Welcome to the advanced Python web application!'

# Used by the Kubernetes liveness and readiness probes
@app.route('/health')
def health():
    return jsonify(status='ok')

@app.route('/readiness')
def readiness():
    db.session.execute(db.text('SELECT 1'))
    return jsonify(status='ready')

@app.route('/users')
def list_users():
    users = User.query.all()
    user_list = [{'id': user.id, 'username': user.username} for user in users]
    return jsonify(user_list)

@app.route('/user/<int:user_id>')
def get_user(user_id):
    user = db.session.get(User, user_id)
    if user:
        return jsonify(id=user.id, username=user.username)
    return jsonify(error='User not found'), 404

@app.route('/create_user', methods=['POST'])
def create_user():
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    if not isinstance(username, str) or not 0 < len(username) <= 80:
        return jsonify(error='username must be a string of 1-80 characters'), 400
    if User.query.filter_by(username=username).first():
        return jsonify(error='username already exists'), 409
    new_user = User(username=username)
    db.session.add(new_user)
    db.session.commit()
    return jsonify(id=new_user.id), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', '8080')))
