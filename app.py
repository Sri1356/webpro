from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
CORS(app)

# Book Model
class Book(db.Model):
    book_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    
    def to_dict(self):
        return {
            'book_id': self.book_id,
            'title': self.title,
            'author': self.author,
            'price': self.price
        }

# Create tables
with app.app_context():
    db.create_all()

# API Endpoints
@app.route('/books', methods=['GET'])
def get_books():
    books = Book.query.all()
    return jsonify([book.to_dict() for book in books])

@app.route('/books', methods=['POST'])
def add_book():
    try:
        data = request.get_json()
        
        # Validate required fields
        if not all(k in data for k in ['title', 'author', 'price']):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Create new book
        new_book = Book(
            title=data['title'],
            author=data['author'],
            price=float(data['price'])
        )
        
        db.session.add(new_book)
        db.session.commit()
        
        return jsonify(new_book.to_dict()), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)