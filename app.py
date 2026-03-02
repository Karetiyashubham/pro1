from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
from datetime import datetime
import sqlite3
from string import Template
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'google_secret_key'

@app.route('/')
def index():
    # This is the variable you want to show
    user_name = "Alex" 
    return render_template('login.html', name=user_name)

###########################################################################







def get_total_sales_vendor():
    db = None
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        
        # Querying the specific columns from your stock_purchase table
        query = """
            SELECT id, purchase_date, supplier_name, item_details, 
                   payment_mode, amount, created_at 
            FROM stock_purchases
            ORDER BY purchase_date DESC
        """
        cursor.execute(query)
        results = cursor.fetchall()
        
        cursor.close()
        # Ensure we return an empty list if results is None
        return results if results is not None else []
    except Exception as e:
        print(f"Error: {e}")
        return []
    finally:
        if db: db.close()
def get_total_sales_client():
    db = None
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        
        # Updated to include the new 'client_name' column
        query = """
            SELECT 
                id, 
                transaction_date, 
                client_name, 
                item_name, 
                quantity, 
                unit_price, 
                total_amount, 
                payment_mode, 
                created_at 
            FROM stock_sales
            ORDER BY transaction_date DESC
        """
        cursor.execute(query)
        results = cursor.fetchall()
        
        cursor.close()
        return results if results else []
    except Exception as e:
        print(f"Error fetching client sales: {e}")
        return []
    finally:
        if db: db.close()





















def get_total_sales():
    try:
        db = get_db_connection() # Use your existing MySQL helper
        cursor = db.cursor()
        cursor.execute("SELECT SUM(total_amount) FROM stock_sales")
        result = cursor.fetchone()
        db.close()
        # MySQL returns (Decimal('0.00'),) or (None,)
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching sales: {e}")
        return 0
    ################
def get_total_purchase():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Changed 'total_amount' to 'amount' to match your schema
        cursor.execute("SELECT SUM(amount) FROM stock_purchases")
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return 0
    ########################
def get_total_opening():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Changed 'total_amount' to 'amount' to match your schema
        cursor.execute("SELECT SUM( total_amount) FROM transactions")
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return 0
    ###########
def get_total_wage():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Changed 'total_amount' to 'amount' to match your schema
        cursor.execute("SELECT SUM( net_salary) FROM payroll")
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return 0
    ###########
def get_total_in():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Changed 'total_amount' to 'amount' to match your schema
        cursor.execute("SELECT SUM(amount) FROM insurance")
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return 0
    ############
def get_total_ad():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Changed 'total_amount' to 'amount' to match your schema
        cursor.execute("SELECT SUM( amount) FROM advertising")
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return 0
######
def  get_total_re():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Changed 'total_amount' to 'amount' to match your schema
        cursor.execute("SELECT SUM(amount) FROM installation_revenue")
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return 0
###################
def  get_total_rent():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Changed 'total_amount' to 'amount' to match your schema
        cursor.execute("SELECT SUM(amount) FROM rent_expenses")
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return 0
####################
def  get_total_utility():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Changed 'total_amount' to 'amount' to match your schema
        cursor.execute("SELECT SUM(amount) FROM utility_expenses")
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return 0
###########
def get_total_draw_interest():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # Use SUM() to get the total interest for all rows
        query = """
            SELECT SUM(ROUND((amount * 0.05 * DATEDIFF(CURDATE(), draw_date)) / 365, 2)) 
            FROM drawings;
        """
        cursor.execute(query)
        result = cursor.fetchone()
        db.close()
        
        # result[0] is now the SUM of calculated_interest
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error fetching interest: {e}")
        return 0

    ##################

def get_total_draws_interest():
    try:
        db = get_db_connection() 
        cursor = db.cursor()
        # FIX: Changed 'draw_date' to 'transaction_date' to match Capital table schema
        query = """
            SELECT SUM(ROUND((amount * 0.05 * DATEDIFF(CURDATE(), transaction_date)) / 365, 2)) 
            FROM capital;
        """
        cursor.execute(query)
        result = cursor.fetchone()
        db.close()
        return result[0] if result[0] is not None else 0
    except Exception as e:
        print(f"Error in Capital Interest: {e}")
        return 0


def get_fixed_assets():
    try:
        db = get_db_connection()
        # Ensure dictionary=True is set here
        cursor = db.cursor(dictionary=True) 
        
        # 1. Fetch individual rows
        cursor.execute("SELECT * FROM company_assets ORDER BY purchase_date DESC")
        assets = cursor.fetchall()
        
        # 2. Fetch the total sum using your alias code
        cursor.execute("SELECT SUM(purchase_value) AS total FROM company_assets")
        result = cursor.fetchone()
        
        # Your logic: safely handle empty tables
        total_value = result['total'] 
        
        db.close()
        return assets, total_value
    except Exception as e:
        print(f"Error: {e}")
        return [], 0


    ############
def get_total_capital():
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        
        # SQL query to sum the amount column from your capital table
        cursor.execute("SELECT SUM(amount) AS total_cap FROM capital")
        result = cursor.fetchone()
        
        # Handle cases where the table might be empty (returns 0 instead of None)
        total_capital = result['total_cap'] if result and result['total_cap'] is not None else 0
        
        db.close()
        return total_capital
    except Exception as e:
        print(f"Error fetching capital: {e}")
        return 0


    #############
def get_cash_balance():
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        
        # Filtering specifically for 'cash'
        query = "SELECT SUM(amount) AS total FROM capital WHERE mode_of_payment = 'cash'"
        cursor.execute(query)
        result = cursor.fetchone()
        
        db.close()
        # Ensure we return 0 if result is None or total is None
        return result['total'] if result and result['total'] else 0.00
    except Exception as e:
        print(f"Error fetching cash balance: {e}")
        return 0.00

def get_bank_balance():
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        
        # Filtering specifically for 'bank'
        query = "SELECT SUM(amount) AS total FROM capital WHERE mode_of_payment = 'bank'"
        cursor.execute(query)
        result = cursor.fetchone()
        
        db.close()
        return result['total'] if result and result['total'] else 0.00
    except Exception as e:
        print(f"Error fetching bank balance: {e}")
        return 0.00

def get_total_drawings():
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        
        # Renamed alias to total_drawings for clarity
        cursor.execute("SELECT SUM(amount) AS total_drawings FROM drawings")
        result = cursor.fetchone()
        
        db.close()
        
        # Return 0 if result or the sum is None
        if result and result['total_drawings'] is not None:
            return float(result['total_drawings'])
        return 0.0
    except Exception as e:
        print(f"Error fetching drawings: {e}")
        return 0.0



def get_all_purchases():
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        
        # 1. Fetch all records from the table
        query = "SELECT id, purchase_date, supplier_name, item_details, payment_mode, amount, created_at FROM purchases"
        cursor.execute(query)
        records = cursor.fetchall()
        
        # 2. Get the total number of records
        total_count = len(records)
        
        db.close()
        
        return {
            "records": records,
            "total_count": total_count
        }
        
    except Exception as e:
        print(f"Error fetching purchases: {e}")
        return {
            "records": [],
            "total_count": 0
        }

   
    ####################################################################

    
# --- HELPER FUNCTION: DATABASE CONNECTION ---
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="solar_accounting"
    )

# --- CHECK USER IN MYSQL ---
def check_user(username, password):
    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True) 
        query = "SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(query, (username, password))
        user = cursor.fetchone()
        db.close()
        return user
    except Exception as e:
        print(f"Database Error: {e}")
        return None

# --- ROUTES ---

@app.route('/')
def login_page():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    name = request.form.get('username')
    password = request.form.get('password')
    user = check_user(name, password)
    
    if user:
        session['user_name'] = name
        return redirect(url_for('home'))
    
    return "Invalid Login! <a href='/'>Try again</a>"

@app.route('/logout')
def logout():
    session.clear() 
    return redirect(url_for('login_page'))

@app.route('/home')
def home():

    
    if 'user_name' in session:
        #######################
        drawings_total = get_total_drawings()
        current_cash = get_cash_balance()
        current_bank = get_bank_balance()
        
        total_capital_val = get_total_capital()
        all_assets, total_asset_val = get_fixed_assets()
        total_capi = get_total_draws_interest()  
        total_draw = get_total_draw_interest()
        total_rent=get_total_rent()
        total_utility=get_total_utility()
        total_re=get_total_re()
        ###########
        total_wage=get_total_wage()
        total_in=get_total_in()
        total_ad=get_total_ad()
        opening_val=get_total_opening()
        purchase_val = get_total_purchase()
        sales_val = get_total_sales() 





        #######################


        
        return render_template('home.html',draw_val=drawings_total,cash_val=current_cash,bank_val=current_bank,capital_val=total_capital_val,assets=all_assets,total_val=total_asset_val,interests=total_capi,interest=total_draw,rent=total_rent,utility=total_utility,total_sales_value=sales_val,total_purchase_value=purchase_val,total_opening_value=opening_val,wages=total_wage,ins=total_in,ads=total_ad,installation_revenue=total_re, name=session['user_name'])
    return redirect(url_for('login_page'))

@app.route('/capital', methods=['GET', 'POST'])
def capital():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        entry_date = request.form.get('entry_date')
        mode = request.form.get('investment_type')
        amt = request.form.get('amount')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            query = "INSERT INTO capital (transaction_date, mode_of_payment, amount) VALUES (%s, %s, %s)"
            cursor.execute(query, (entry_date, mode, amt))
            db.commit()
            db.close()
            return "<script>alert('✅ SUCCESS'); window.location='/capital';</script>"
        except Exception as e:
            return f"Error: {e}"
    return render_template('capital.html')

@app.route('/drawings', methods=['GET', 'POST'])
def drawings():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        draw_date = request.form.get('draw_date')
        mode = request.form.get('draw_mode')
        amt = request.form.get('amount')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            query = "INSERT INTO drawings (draw_date, draw_mode, amount) VALUES (%s, %s, %s)"
            cursor.execute(query, (draw_date, mode, amt))
            db.commit()
            db.close()
            return "<script>alert('✅ DRAWING RECORDED SUCCESSFULLY'); window.location='/drawings';</script>"
        except Exception as e:
            return f"Error: {e}"
    return render_template('drawings.html')

@app.route('/payroll', methods=['GET', 'POST'])
def payroll():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        emp_name = request.form.get('emp_name')
        month = request.form.get('salary_month')
        pay_date = request.form.get('pay_date')
        try:
            basic = float(request.form.get('basic_salary') or 0)
            allow = float(request.form.get('allowances') or 0)
            deduct = float(request.form.get('deductions') or 0)
            net_salary = basic + allow - deduct
            mode = request.form.get('pay_mode')
            db = get_db_connection()
            cursor = db.cursor()
            query = """INSERT INTO payroll (employee_name, salary_month, payment_date, basic_salary, 
                       allowances, deductions, net_salary, payment_mode) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
            cursor.execute(query, (emp_name, month, pay_date, basic, allow, deduct, net_salary, mode))
            db.commit()
            db.close()
            return f"<script>alert('✅ Payroll Authorized!\\nNet Paid: ₹{net_salary}'); window.location='/payroll';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('payroll.html')

@app.route('/rent', methods=['GET', 'POST'])
def rent():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        amt = request.form.get('amount')
        pay_date = request.form.get('payment_date')
        mode = request.form.get('method')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            query = "INSERT INTO rent_expenses (amount, payment_date, payment_method) VALUES (%s, %s, %s)"
            cursor.execute(query, (amt, pay_date, mode))
            db.commit()
            db.close()
            return "<script>alert('✅ RENT RECORDED'); window.location='/rent';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('rent.html')

@app.route('/utility', methods=['GET', 'POST'])
def utility():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    if request.method == 'POST':
        category = request.form.get('category')
        bill_ref = request.form.get('bill_number')
        amt = request.form.get('amount')
        pay_date = request.form.get('payment_date')
        mode = request.form.get('method')
        try:
            query = "INSERT INTO utility_expenses (category, bill_number, amount, payment_date, payment_method) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (category, bill_ref, amt, pay_date, mode))
            db.commit()
            return "<script>alert('✅ Utility Record Saved!'); window.location='/utility';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    cursor.execute("SELECT category, payment_date, amount FROM utility_expenses ORDER BY payment_date DESC LIMIT 5")
    history = cursor.fetchall()
    db.close()
    return render_template('utility.html', history=history)

@app.route('/insurance', methods=['GET', 'POST'])
def insurance():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        posting_date = request.form.get('date')
        ins_type = request.form.get('type')
        policy_no = request.form.get('policy_no')
        mode = request.form.get('mode')
        amount = request.form.get('amount')
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = "INSERT INTO insurance (posting_date, insurance_type, policy_no, payment_mode, amount) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (posting_date, ins_type, policy_no, mode, amount))
            conn.commit()
            conn.close()
            return f"<script>alert('✅ Insurance Voucher {policy_no} Saved!'); window.location='/insurance';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('insurance.html')

@app.route('/advertising', methods=['GET', 'POST'])
def advertising():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        p_date = request.form.get('date')
        platform = request.form.get('platform')
        ref_no = request.form.get('ref_no')
        mode = request.form.get('mode')
        amount = request.form.get('amount')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            query = "INSERT INTO advertising (posting_date, ad_platform, reference_no, payment_mode, amount) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (p_date, platform, ref_no, mode, amount))
            db.commit()
            db.close()
            return "<script>alert('✅ Advertising Expense Saved!'); window.location='/advertising';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('advertising.html')

@app.route('/installation', methods=['GET', 'POST'])
def installation():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        service_date = request.form.get('date')
        client = request.form.get('client_name')
        capacity = request.form.get('capacity')
        mode = request.form.get('mode')
        amount = request.form.get('amount')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            query = "INSERT INTO installation_revenue (service_date, client_name, system_capacity, payment_mode, amount) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (service_date, client, capacity, mode, amount))
            db.commit()
            db.close()
            return f"<script>alert('✅ Revenue Recorded!'); window.location='/installation';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('installation.html')

@app.route('/purchase', methods=['GET', 'POST'])
def purchase():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        p_date = request.form.get('date')
        supplier = request.form.get('supplier')
        details = request.form.get('details')
        mode = request.form.get('mode')
        amount = request.form.get('amount')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            query = "INSERT INTO stock_purchases (purchase_date, supplier_name, item_details, payment_mode, amount) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (p_date, supplier, details, mode, amount))
            db.commit()
            db.close()
            return "<script>alert('✅ Purchase Recorded!'); window.location='/purchase';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('purchase.html')

@app.route('/sell_stock', methods=['GET', 'POST'])
def sell_stock():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        item = request.form.get('item_name')
        qty = int(request.form.get('quantity') or 0)
        price = float(request.form.get('unit_price') or 0)
        mode = request.form.get('payment_mode')
        date = request.form.get('date')
        total = qty * price
        try:
            db = get_db_connection()
            cursor = db.cursor()
            query = "INSERT INTO stock_sales (transaction_date, item_name, quantity, unit_price, total_amount, payment_mode) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(query, (date, item, qty, price, total, mode))
            db.commit()
            db.close()
            return f"<script>alert('📈 Sale Recorded! Total: ₹{total}'); window.location='/sell_stock';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('sell_stock.html')

@app.route('/asset_entry', methods=['GET', 'POST'])
def asset_entry():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        p_date = request.form.get('date')
        name = request.form.get('asset_name')
        a_type = request.form.get('type')
        loc = request.form.get('location')
        val = request.form.get('value')
        mode = request.form.get('mode')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            query = "INSERT INTO company_assets (purchase_date, asset_name, asset_type, location, purchase_value, payment_mode) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(query, (p_date, name, a_type, loc, val, mode))
            db.commit()
            db.close()
            return f"<script>alert('🏢 Asset {name} added!'); window.location='/asset_entry';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('asset_entry.html')


@app.route('/bank_cash', methods=['GET', 'POST'])
def bank_to_cash():
    if 'user_name' not in session: return redirect(url_for('login_page'))
    if request.method == 'POST':
        amt = request.form.get('amount')
        source = request.form.get('source_from')
        t_date = request.form.get('transaction_date')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            # Matches your DB: amount, type, source_from, transaction_date
            query = """INSERT INTO bank_cash (amount, type, source_from, transaction_date) 
                       VALUES (%s, %s, %s, %s)"""
            cursor.execute(query, (amt, 'Deposit', source, t_date))
            db.commit()
            db.close()
            return "<script>alert('✅ Cash Entry Saved Successfully'); window.location='/bank_cash';</script>"
        except Exception as e:
            return f"Database Error: {e}"
    return render_template('bank_cash.html')

@app.route('/cash_bank', methods=['GET', 'POST'])
def cash_to_bank():
    if 'user_name' not in session: 
        return redirect(url_for('login_page'))
    
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        amt = request.form.get('amount')
        source = request.form.get('source_from')
        t_date = request.form.get('transaction_date')
        
        try:
            # Inserting into your MySQL table
            query = """INSERT INTO cash_bank (amount, source_from, transaction_date) 
                       VALUES (%s, %s, %s)"""
            cursor.execute(query, (amt, source, t_date))
            db.commit()
            return "<script>alert('✅ Cash deposited to Bank!'); window.location='/cash_bank';</script>"
        except Exception as e:
            return f"Database Error: {e}"
        finally:
            db.close()

    # GET Request: Fetch the history to show in the table
    cursor.execute("SELECT * FROM cash_bank ORDER BY created_at DESC")
    history = cursor.fetchall()
    db.close()
    
    return render_template('cash_bank.html', transactions=history)


# --- MODULE ROUTES ---
@app.route('/accounting')
def accounting():
    if 'user_name' in session:
        # 1. Fetch the value from your database function
        drawings_total = get_total_drawings()
        current_cash = get_cash_balance()
        current_bank = get_bank_balance()
        
        total_capital_val = get_total_capital()
        all_assets, total_asset_val = get_fixed_assets()
        total_capi = get_total_draws_interest()  
        total_draw = get_total_draw_interest()
        total_rent=get_total_rent()
        total_utility=get_total_utility()
        total_re=get_total_re()
        ###########
        total_wage=get_total_wage()
        total_in=get_total_in()
        total_ad=get_total_ad()
        opening_val=get_total_opening()
        purchase_val = get_total_purchase()
        sales_val = get_total_sales() 
        
        # 2. Pass the value to the HTML using a keyword argument
        return render_template('accounting.html',draw_val=drawings_total,cash_val=current_cash,bank_val=current_bank,capital_val=total_capital_val,assets=all_assets,total_val=total_asset_val,interests=total_capi,interest=total_draw,rent=total_rent,utility=total_utility,total_sales_value=sales_val,total_purchase_value=purchase_val,total_opening_value=opening_val,wages=total_wage,ins=total_in,ads=total_ad,installation_revenue=total_re)
    
    return redirect(url_for('login_page'))

@app.route('/gst')
def gst_module():
    if 'user_name' in session:
        drawings_total = get_total_drawings()
        current_cash = get_cash_balance()
        current_bank = get_bank_balance()
        
        total_capital_val = get_total_capital()
        all_assets, total_asset_val = get_fixed_assets()
        total_capi = get_total_draws_interest()  
        total_draw = get_total_draw_interest()
        total_rent=get_total_rent()
        total_utility=get_total_utility()
        total_re=get_total_re()
        ###########
        total_wage=get_total_wage()
        total_in=get_total_in()
        total_ad=get_total_ad()
        opening_val=get_total_opening()
        purchase_val = get_total_purchase()
        sales_val = get_total_sales() 
    return render_template('gst.html',draw_val=drawings_total,cash_val=current_cash,bank_val=current_bank,capital_val=total_capital_val,assets=all_assets,total_val=total_asset_val,interests=total_capi,interest=total_draw,rent=total_rent,utility=total_utility,total_sales_value=sales_val,total_purchase_value=purchase_val,total_opening_value=opening_val,wages=total_wage,ins=total_in,ads=total_ad,installation_revenue=total_re)
    return redirect(url_for('login_page'))

@app.route('/bank')
def bank_module():
    if 'user_name' in session:
        # The frontend fetches data via /api/ledger/ index on load
        return render_template('bank.html')
    return redirect(url_for('login_page'))

@app.route('/api/ledger/<int:month_index>')
def api_ledger(month_index):
    # Mapping Slider Index (0=Apr 2025 ... 11=Mar 2026)
    fiscal_months = [4, 5, 6, 7, 8, 9, 10, 11, 12, 1, 2, 3]
    target_month = fiscal_months[month_index]
    target_year = 2025 if target_month >= 4 else 2026
    start_of_month = f"{target_year}-{target_month:02d}-01"

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    
    data = {
        "opening": {"cash": 0, "bank": 0},
        "receipts": {"cash": 0, "bank": 0},
        "payments": {"cash": 0, "bank": 0}
    }

    try:
        # --- 1. DYNAMIC OPENING BALANCE ---
        # Sums everything BEFORE the start of the selected month
        def get_historical_balance(date_limit, mode):
            # Receipts (+)
            cursor.execute("SELECT SUM(total_amount) as s FROM stock_sales WHERE transaction_date < %s AND payment_mode LIKE %s", (date_limit, f'%{mode}%'))
            r1 = cursor.fetchone()['s'] or 0
            cursor.execute("SELECT SUM(amount) as s FROM installation_revenue WHERE service_date < %s AND payment_mode LIKE %s", (date_limit, f'%{mode}%'))
            r2 = cursor.fetchone()['s'] or 0
            cursor.execute("SELECT SUM(amount) as s FROM capital WHERE date < %s AND payment_mode LIKE %s", (date_limit, f'%{mode}%'))
            r3 = cursor.fetchone()['s'] or 0

            # Payments (-)
            cursor.execute("SELECT SUM(amount) as s FROM stock_purchases WHERE purchase_date < %s AND payment_mode LIKE %s", (date_limit, f'%{mode}%'))
            p1 = cursor.fetchone()['s'] or 0
            cursor.execute("SELECT SUM(net_salary) as s FROM payroll WHERE payment_date < %s AND payment_mode LIKE %s", (date_limit, f'%{mode}%'))
            p2 = cursor.fetchone()['s'] or 0
            cursor.execute("SELECT SUM(amount) as s FROM utility_expenses WHERE payment_date < %s AND payment_method LIKE %s", (date_limit, f'%{mode}%'))
            p3 = cursor.fetchone()['s'] or 0
            cursor.execute("SELECT SUM(amount) as s FROM advertising WHERE payment_date < %s AND payment_mode LIKE %s", (date_limit, f'%{mode}%'))
            p4 = cursor.fetchone()['s'] or 0
            cursor.execute("SELECT SUM(asset_value) as s FROM company_assets WHERE purchase_date < %s AND payment_mode LIKE %s", (date_limit, f'%{mode}%'))
            p5 = cursor.fetchone()['s'] or 0
            
            return (r1 + r2 + r3) - (p1 + p2 + p3 + p4 + p5)

        data["opening"]["cash"] = get_historical_balance(start_of_month, 'cash')
        data["opening"]["bank"] = get_historical_balance(start_of_month, 'bank')

        # --- 2. CURRENT MONTH RECEIPTS ---
        # Stock Sales & Installation
        cursor.execute("SELECT SUM(total_amount) as t, payment_mode as m FROM stock_sales WHERE MONTH(transaction_date)=%s AND YEAR(transaction_date)=%s GROUP BY m", (target_month, target_year))
        for r in cursor.fetchall():
            k = "cash" if "cash" in r['m'].lower() else "bank"
            data["receipts"][k] += float(r['t'] or 0)

        # --- 3. CURRENT MONTH PAYMENTS ---
        # Combined logic for all expense tables
        for table, col in [('stock_purchases','payment_mode'), ('payroll','payment_mode'), ('utility_expenses','payment_method'), ('advertising','payment_mode')]:
            cursor.execute(f"SELECT SUM(amount if '{table}'!='payroll' else net_salary) as t, {col} as m FROM {table} WHERE MONTH(payment_date if '{table}'!='stock_purchases' else purchase_date)=%s AND YEAR(payment_date if '{table}'!='stock_purchases' else purchase_date)=%s GROUP BY m", (target_month, target_year))
            for r in cursor.fetchall():
                k = "cash" if "cash" in (r['m'] or "").lower() else "bank"
                data["payments"][k] += float(r['t'] or 0)

        return jsonify(data)
    finally:
        db.close()

@app.route('/report')
def report_module():
    if 'user_name' in session:
        drawings_total = get_total_drawings()
        current_cash = get_cash_balance()
        current_bank = get_bank_balance()
        
        total_capital_val = get_total_capital()
        all_assets, total_asset_val = get_fixed_assets()
        total_capi = get_total_draws_interest()  
        total_draw = get_total_draw_interest()
        total_rent=get_total_rent()
        total_utility=get_total_utility()
        total_re=get_total_re()
        ###########
        total_wage=get_total_wage()
        total_in=get_total_in()
        total_ad=get_total_ad()
        opening_val=get_total_opening()
        purchase_val = get_total_purchase()
        sales_val = get_total_sales() 





        return render_template('report.html',draw_val=drawings_total,cash_val=current_cash,bank_val=current_bank,capital_val=total_capital_val,assets=all_assets,total_val=total_asset_val,interests=total_capi,interest=total_draw,rent=total_rent,utility=total_utility,total_sales_value=sales_val,total_purchase_value=purchase_val,total_opening_value=opening_val,wages=total_wage,ins=total_in,ads=total_ad,installation_revenue=total_re)
    return redirect(url_for('login_page'))

@app.route('/asset')
def asset_module():
    if 'user_name' in session:
        return render_template('asset.html')
    return redirect(url_for('login_page'))

@app.route('/setting')
def setting_module():
    if 'user_name' in session: return render_template('setting.html')
    return redirect(url_for('login_page'))

@app.route('/client')
def client_module():
    if 'user_name' in session:
        # Fetch actual data from DB
        client_sales = get_total_sales_client()
        return render_template('client.html', sales=client_sales)
    
    return redirect(url_for('login_page'))





@app.route('/vendor')
def vendor_module():
    if 'user_name' in session:
        # Fetch data from the DB
        sales_data = get_total_sales_vendor()
        
        # Calculate summary stats (Optional but helpful)
        total_value = sum(item['amount'] for item in sales_data)
        
        return render_template('vendor.html', 
                               sales=sales_data, 
                               total_value=total_value)
    
    return redirect(url_for('login_page'))

if __name__ == '__main__':
    app.run(debug=True)
