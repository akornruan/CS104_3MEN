from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

DATABASE = 'gaming_gear_shop.db'


# =========================
# HOME PAGE
# =========================
@app.route('/')
def index():

    category_id = request.args.get('category')

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # ดึง categories
    cursor.execute("SELECT * FROM categories")
    categories = cursor.fetchall()

    # Filter
    if category_id:
        cursor.execute("""
        SELECT products.*, categories.category_name
        FROM products
        JOIN categories
        ON products.category_id = categories.category_id
        WHERE products.category_id = ?
        """, (category_id,))
    else:
        cursor.execute("""
        SELECT products.*, categories.category_name
        FROM products
        JOIN categories
        ON products.category_id = categories.category_id
        """)

    products = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        products=products,
        categories=categories
    )


# =========================
# ADD PRODUCT
# =========================
@app.route('/add', methods=['GET', 'POST'])
def add_product():

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM categories")
    categories = cursor.fetchall()

    if request.method == 'POST':

        product_name = request.form['product_name']
        product_price = request.form['product_price']
        product_stock = request.form['product_stock']
        product_description = request.form['product_description']
        product_image_url = request.form['product_image_url']
        category_id = request.form['category_id']

        cursor.execute("""
        INSERT INTO products (
            product_name,
            product_price,
            product_stock,
            product_description,
            product_image_url,
            category_id
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            product_name,
            product_price,
            product_stock,
            product_description,
            product_image_url,
            category_id
        ))

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template(
        'add_product.html',
        categories=categories
    )


# =========================
# EDIT PRODUCT
# =========================
@app.route('/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM categories")
    categories = cursor.fetchall()

    cursor.execute("""
    SELECT * FROM products
    WHERE product_id = ?
    """, (product_id,))

    product = cursor.fetchone()

    if request.method == 'POST':

        cursor.execute("""
        UPDATE products
        SET
            product_name = ?,
            product_price = ?,
            product_stock = ?,
            product_description = ?,
            product_image_url = ?,
            category_id = ?
        WHERE product_id = ?
        """, (
            request.form['product_name'],
            request.form['product_price'],
            request.form['product_stock'],
            request.form['product_description'],
            request.form['product_image_url'],
            request.form['category_id'],
            product_id
        ))

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template(
        'edit_product.html',
        product=product,
        categories=categories
    )


# =========================
# DELETE PRODUCT
# =========================
@app.route('/delete/<int:product_id>')
def delete_product(product_id):

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM products
    WHERE product_id = ?
    """, (product_id,))

    conn.commit()
    conn.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)