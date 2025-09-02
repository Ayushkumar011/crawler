from flask import Flask, render_template, request, redirect, url_for
from olx_crawler import search_olx
from database import create_connection, insert_product, get_all_products, update_deal_status, create_table

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    query = request.form['query']
    if not query:
        return redirect(url_for('index'))

    products = search_olx(query)

    # For now, just print the products to the console
    for product in products:
        print(product)

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
