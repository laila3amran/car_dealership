from flask import Flask, render_template, request, redirect, url_for, flash
from database.index import get_connection

app = Flask(__name__)
app.secret_key = "mysecretkey7502"

# -----------------------------
# Test PostgreSQL connection
# -----------------------------
@app.route('/test-db')
def test_db():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        cur.close()
        conn.close()
        return f"Connected to PostgreSQL! Version: {db_version[0]}"
    except Exception as e:
        return f"Error connecting to PostgreSQL: {e}"


# -----------------------------
# List Vehicles with pagination and search
# -----------------------------
@app.route('/')
def vehicles_list():
    conn = get_connection()
    cur = conn.cursor()

    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = 6
    offset = (page - 1) * per_page

    # Search
    search = request.args.get('search', '', type=str)

    if search:
        cur.execute("""
            SELECT * FROM vehicles
            WHERE brand ILIKE %s OR model ILIKE %s
            ORDER BY id ASC
            LIMIT %s OFFSET %s
        """, (f'%{search}%', f'%{search}%', per_page, offset))
        vehicles = cur.fetchall()

        cur.execute("""
            SELECT COUNT(*) FROM vehicles
            WHERE brand ILIKE %s OR model ILIKE %s
        """, (f'%{search}%', f'%{search}%'))
        total = cur.fetchone()[0]
    else:
        cur.execute("SELECT * FROM vehicles ORDER BY id ASC LIMIT %s OFFSET %s", (per_page, offset))
        vehicles = cur.fetchall()

        cur.execute("SELECT COUNT(*) FROM vehicles")
        total = cur.fetchone()[0]

    cur.close()
    conn.close()


    total_pages = (total + per_page - 1) // per_page
    return render_template('index.html', vehicles=vehicles, page=page, total_pages=total_pages, search=search)


# -----------------------------
# Create Vehicle
# -----------------------------
@app.route('/vehicles/create', methods=['GET', 'POST'])
def create_vehicle():
    if request.method == 'POST':
        brand = request.form['brand']
        model = request.form['model']
        year = request.form['year']
        price = request.form['price']

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO vehicles (brand, model, year, price) VALUES (%s,%s,%s,%s)",
                    (brand, model, year, price))
        conn.commit()
        cur.close()
        conn.close()

        flash("Vehicle added successfully!")
        return redirect(url_for('vehicles_list'))

    return render_template('create.html')


# -----------------------------
# Edit Vehicle
# -----------------------------
@app.route('/vehicles/edit/<int:id>', methods=['GET', 'POST'])
def edit_vehicle(id):
    conn = get_connection()
    cur = conn.cursor()
    if request.method == 'POST':
        brand = request.form['brand']
        model = request.form['model']
        year = request.form['year']
        price = request.form['price']

        cur.execute("UPDATE vehicles SET brand=%s, model=%s, year=%s, price=%s WHERE id=%s",
                    (brand, model, year, price, id))
        conn.commit()
        cur.close()
        conn.close()

        flash("Vehicle updated successfully!")
        return redirect(url_for('vehicles_list'))

    cur.execute("SELECT * FROM vehicles WHERE id=%s", (id,))
    vehicle = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit.html', vehicle=vehicle)


# -----------------------------
# Delete Vehicle
# -----------------------------
@app.route('/vehicles/delete/<int:id>')
def delete_vehicle(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM vehicles WHERE id=%s", (id,))
    conn.commit()
    cur.close()
    conn.close()
    flash("Vehicle deleted successfully!")
    return redirect(url_for('vehicles_list'))


# -----------------------------
# List Salespeople
# -----------------------------
# @app.route('/salespeople')
# def list_salespeople():
#     conn = get_connection()
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM salespeople ORDER BY id ASC;")
#     salespeople = cur.fetchall()
#     cur.close()
#     conn.close()
#     return render_template('salespeople_index.html', salespeople=salespeople)

# List Salespeople with pagination and search
@app.route('/salespeople')
def list_salespeople():
    conn = get_connection()
    cur = conn.cursor()

    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = 6
    offset = (page - 1) * per_page

    # Search
    search = request.args.get('search', '', type=str)

    if search:
        cur.execute("""
            SELECT * FROM salespeople
            WHERE name ILIKE %s OR email ILIKE %s
            ORDER BY id ASC
            LIMIT %s OFFSET %s
        """, (f'%{search}%', f'%{search}%', per_page, offset))
        salespeople = cur.fetchall()

        cur.execute("""
            SELECT COUNT(*) FROM salespeople
            WHERE name ILIKE %s OR email ILIKE %s
        """, (f'%{search}%', f'%{search}%'))
        total = cur.fetchone()[0]
    else:
        cur.execute("SELECT * FROM salespeople ORDER BY id ASC LIMIT %s OFFSET %s", (per_page, offset))
        salespeople = cur.fetchall()

        cur.execute("SELECT COUNT(*) FROM salespeople")
        total = cur.fetchone()[0]

    cur.close()
    conn.close()

    total_pages = (total + per_page - 1) // per_page
    return render_template('salespeople/index.html', salespeople=salespeople, page=page, total_pages=total_pages, search=search)


# -----------------------------
# Create Salesperson
# -----------------------------
@app.route('/salespeople/create', methods=['GET', 'POST'])
def create_salesperson():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO salespeople (name, email, phone) VALUES (%s,%s,%s)",
                    (name, email, phone))
        conn.commit()
        cur.close()
        conn.close()

        flash("Salesperson added successfully!")
        return redirect(url_for('list_salespeople'))

    return render_template('salespeople_create.html')


# -----------------------------
# Edit Salesperson
# -----------------------------
@app.route('/salespeople/edit/<int:id>', methods=['GET', 'POST'])
def edit_salesperson(id):
    conn = get_connection()
    cur = conn.cursor()
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']

        cur.execute("UPDATE salespeople SET name=%s, email=%s, phone=%s WHERE id=%s",
                    (name, email, phone, id))
        conn.commit()
        cur.close()
        conn.close()

        flash("Salesperson updated successfully!")
        return redirect(url_for('list_salespeople'))

    cur.execute("SELECT * FROM salespeople WHERE id=%s", (id,))
    sp = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('salespeople_edit.html', sp=sp)


# -----------------------------
# Delete Salesperson
# -----------------------------
@app.route('/salespeople/delete/<int:id>')
def delete_salesperson(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM salespeople WHERE id=%s", (id,))
    conn.commit()
    cur.close()
    conn.close()
    flash("Salesperson deleted successfully!")
    return redirect(url_for('list_salespeople'))






# -----------------------------
# List Customers
# -----------------------------
# @app.route('/customers')
# def list_customers():
#     conn = get_connection()
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM customers ORDER BY id ASC;")
#     customers = cur.fetchall()
#     cur.close()
#     conn.close()
#     return render_template('customers/index.html', customers=customers)
# List Customers with pagination and search
@app.route('/customers')
def list_customers():
    conn = get_connection()
    cur = conn.cursor()

    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = 6
    offset = (page - 1) * per_page

    # Search
    search = request.args.get('search', '', type=str)

    if search:
        cur.execute("""
            SELECT * FROM customers
            WHERE name ILIKE %s OR email ILIKE %s
            ORDER BY id ASC
            LIMIT %s OFFSET %s
        """, (f'%{search}%', f'%{search}%', per_page, offset))
        customers = cur.fetchall()

        cur.execute("""
            SELECT COUNT(*) FROM customers
            WHERE name ILIKE %s OR email ILIKE %s
        """, (f'%{search}%', f'%{search}%'))
        total = cur.fetchone()[0]
    else:
        cur.execute("SELECT * FROM customers ORDER BY id ASC LIMIT %s OFFSET %s", (per_page, offset))
        customers = cur.fetchall()

        cur.execute("SELECT COUNT(*) FROM customers")
        total = cur.fetchone()[0]

    cur.close()
    conn.close()

    total_pages = (total + per_page - 1) // per_page
    return render_template('customers/index.html', customers=customers, page=page, total_pages=total_pages, search=search)


# -----------------------------
# Create Customer
# -----------------------------
@app.route('/customers/create', methods=['GET', 'POST'])
def create_customer():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO customers (name, email, phone) VALUES (%s, %s, %s)", (name, email, phone))
        conn.commit()
        cur.close()
        conn.close()

        flash("Customer added successfully!")
        return redirect(url_for('list_customers'))

    return render_template('customers/create.html')

# -----------------------------
# Edit Customer
# -----------------------------
@app.route('/customers/edit/<int:id>', methods=['GET', 'POST'])
def edit_customer(id):
    conn = get_connection()
    cur = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']

        cur.execute("UPDATE customers SET name=%s, email=%s, phone=%s WHERE id=%s",
                    (name, email, phone, id))
        conn.commit()
        cur.close()
        conn.close()

        flash("Customer updated successfully!")
        return redirect(url_for('list_customers'))

    cur.execute("SELECT * FROM customers WHERE id=%s", (id,))
    c = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('customers/edit.html', c=c)

# -----------------------------
# Delete Customer
# -----------------------------
@app.route('/customers/delete/<int:id>')
def delete_customer(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM customers WHERE id=%s", (id,))
    conn.commit()
    cur.close()
    conn.close()
    flash("Customer deleted successfully!")
    return redirect(url_for('list_customers'))







# List Sales
@app.route('/sales')
def list_sales():
    conn = get_connection()
    cur = conn.cursor()

    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = 6
    offset = (page - 1) * per_page

    # Search (by customer name or vehicle model)
    search = request.args.get('search', '', type=str)

    if search:
        cur.execute("""
            SELECT sales.id, vehicles.brand, vehicles.model, customers.name, salespeople.name, sales.sale_date, sales.sale_price
            FROM sales
            JOIN vehicles ON sales.vehicle_id = vehicles.id
            JOIN customers ON sales.customer_id = customers.id
            JOIN salespeople ON sales.salesperson_id = salespeople.id
            WHERE vehicles.model ILIKE %s OR customers.name ILIKE %s
            ORDER BY sales.id ASC
            LIMIT %s OFFSET %s
        """, (f'%{search}%', f'%{search}%', per_page, offset))

        sales = cur.fetchall()

        cur.execute("""
            SELECT COUNT(*)
            FROM sales
            JOIN vehicles ON sales.vehicle_id = vehicles.id
            JOIN customers ON sales.customer_id = customers.id
            WHERE vehicles.model ILIKE %s OR customers.name ILIKE %s
        """, (f'%{search}%', f'%{search}%'))

        total = cur.fetchone()[0]
    else:
        cur.execute("""
            SELECT sales.id, vehicles.brand, vehicles.model, customers.name, salespeople.name, sales.sale_date, sales.sale_price
            FROM sales
            JOIN vehicles ON sales.vehicle_id = vehicles.id
            JOIN customers ON sales.customer_id = customers.id
            JOIN salespeople ON sales.salesperson_id = salespeople.id
            ORDER BY sales.id ASC
            LIMIT %s OFFSET %s
        """, (per_page, offset))

        sales = cur.fetchall()

        cur.execute("SELECT COUNT(*) FROM sales")
        total = cur.fetchone()[0]

    cur.close()
    conn.close()

    total_pages = (total + per_page - 1) // per_page
    return render_template('sales/index.html', sales=sales, page=page, total_pages=total_pages, search=search)



# Create Sale
@app.route('/sales/create', methods=['GET', 'POST'])
def create_sale():
    conn = get_connection()
    cur = conn.cursor()

    # Get dropdown data
    cur.execute("SELECT id, brand, model FROM vehicles ORDER BY id ASC")
    vehicles = cur.fetchall()

    cur.execute("SELECT id, name FROM customers ORDER BY id ASC")
    customers = cur.fetchall()

    cur.execute("SELECT id, name FROM salespeople ORDER BY id ASC")
    salespeople = cur.fetchall()

    if request.method == 'POST':
        vehicle_id = request.form['vehicle_id']
        customer_id = request.form['customer_id']
        salesperson_id = request.form['salesperson_id']
        sale_date = request.form['sale_date']
        sale_price = request.form['sale_price']

        cur.execute("""
            INSERT INTO sales (vehicle_id, customer_id, salesperson_id, sale_date, sale_price)
            VALUES (%s, %s, %s, %s, %s)
        """, (vehicle_id, customer_id, salesperson_id, sale_date, sale_price))
        conn.commit()
        cur.close()
        conn.close()
        flash("Sale added successfully!")
        return redirect(url_for('list_sales'))

    cur.close()
    conn.close()
    return render_template('sales/create.html', vehicles=vehicles, customers=customers, salespeople=salespeople)


# Edit Sale
@app.route('/sales/edit/<int:id>', methods=['GET', 'POST'])
def edit_sale(id):
    conn = get_connection()
    cur = conn.cursor()

    # Get dropdown data
    cur.execute("SELECT id, brand, model FROM vehicles ORDER BY id ASC")
    vehicles = cur.fetchall()

    cur.execute("SELECT id, name FROM customers ORDER BY id ASC")
    customers = cur.fetchall()

    cur.execute("SELECT id, name FROM salespeople ORDER BY id ASC")
    salespeople = cur.fetchall()

    if request.method == 'POST':
        vehicle_id = request.form['vehicle_id']
        customer_id = request.form['customer_id']
        salesperson_id = request.form['salesperson_id']
        sale_date = request.form['sale_date']
        sale_price = request.form['sale_price']

        cur.execute("""
            UPDATE sales
            SET vehicle_id=%s, customer_id=%s, salesperson_id=%s, sale_date=%s, sale_price=%s
            WHERE id=%s
        """, (vehicle_id, customer_id, salesperson_id, sale_date, sale_price, id))
        conn.commit()
        cur.close()
        conn.close()
        flash("Sale updated successfully!")
        return redirect(url_for('list_sales'))

    # GET request: fetch sale data
    cur.execute("SELECT * FROM sales WHERE id=%s", (id,))
    sale = cur.fetchone()
    cur.close()
    conn.close()

    return render_template('sales/edit.html', sale=sale, vehicles=vehicles, customers=customers, salespeople=salespeople)


# Delete Sale
@app.route('/sales/delete/<int:id>')
def delete_sale(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM sales WHERE id=%s", (id,))
    conn.commit()
    cur.close()
    conn.close()
    flash("Sale deleted successfully!")
    return redirect(url_for('list_sales'))




# Dashboard / Statistics
@app.route('/dashboard')
def dashboard():
    conn = get_connection()
    cur = conn.cursor()

    # Total counts
    cur.execute("SELECT COUNT(*) FROM vehicles")
    total_vehicles = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM customers")
    total_customers = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM sales")
    total_sales = cur.fetchone()[0]

    # Total revenue
    cur.execute("SELECT COALESCE(SUM(sale_price),0) FROM sales")
    total_revenue = cur.fetchone()[0]

    # Vehicles sold per salesperson
    cur.execute("""
        SELECT sp.name, COUNT(s.id) 
        FROM sales s
        JOIN salespeople sp ON s.salesperson_id = sp.id
        GROUP BY sp.name
        ORDER BY COUNT(s.id) DESC
    """)
    sales_per_person = cur.fetchall()

    cur.close()
    conn.close()

    return render_template('stats.html',
                           total_vehicles=total_vehicles,
                           total_customers=total_customers,
                           total_sales=total_sales,
                           total_revenue=total_revenue,
                           sales_per_person=sales_per_person)

if __name__ == "__main__":
    app.run(debug=True)
