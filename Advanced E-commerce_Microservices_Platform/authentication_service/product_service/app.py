import os

from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///products.db')

db = SQLAlchemy(app)


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)

    def serialize(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'quantity': self.quantity,
        }


with app.app_context():
    db.create_all()


@app.route('/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify(products=[product.serialize() for product in products])


@app.route('/products/<int:id>', methods=['GET'])
def get_product(id):
    product = db.session.get(Product, id)
    if product is None:
        return jsonify({'error': 'Product not found'}), 404
    return jsonify(product.serialize())


# Write endpoints are not implemented yet. Returning 501 keeps Flask from
# raising on a None response; add authentication before implementing them.
@app.route('/products', methods=['POST'])
def add_product():
    return jsonify({'error': 'Not implemented'}), 501


@app.route('/products/<int:id>', methods=['PUT'])
def update_product(id):
    return jsonify({'error': 'Not implemented'}), 501


@app.route('/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    return jsonify({'error': 'Not implemented'}), 501


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    # Debug mode stays off: the Werkzeug debugger allows code execution.
    app.run(host=os.getenv('HOST', '0.0.0.0'), port=int(os.getenv('PORT', '5000')))
