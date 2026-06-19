from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Database connection
#conn = mysql.connector.connect(
 #   host="your_host",
 #    user="your_username",
 #  password="your_password",
 #    database="your_database"
 # )
 #cursor = conn.cursor()

# Route for home page
@app.route('/')
def home():
    return render_template('index.html')

# Route for form submission
@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
        owner_name = request.form['owner_name']
        address = request.form['address']
        phone_number = request.form['phone_number']
        email = request.form['email']
        car_model = request.form['car_model']
        service_type = request.form['service_type']
        service_cost = request.form['service_cost']
        service_date = request.form['service_date']
        
        # Insert data into the database
        sql = "INSERT INTO car_service (owner_name, address, phone_number, email, car_model, service_type, service_cost, service_date) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
        values = (owner_name, address, phone_number, email, car_model, service_type, service_cost, service_date)
        #cursor.execute(sql, values)
        #conn.commit()
        
        return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
