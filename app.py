
from flask import Flask,render_template,request,redirect,url_for
import os
import pymysql
import subprocess
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

#check if a device responds to ping

def check_device(ip_address):
    result = subprocess.run(
        ["ping", "-c", "4", ip_address],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return "Online"
    else:
        return "No Response"

# Database connection function
def get_db_connection():
    connection = pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")

    )
  
    return connection

   #Home page
 
@app.route("/")

def home ():
    connection = get_db_connection()
    print("Connected to the database successfully!")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM devices")
    devices = cursor.fetchall()
    total_devices = len(devices)

    device_statuses = []

    for device in devices:
        status = check_device(device[2]) 
        device_statuses.append (status)
        print(device[1],status)

    print(f"Devices retrieved:" , devices)

    online_devices = device_statuses.count("Online")
    no_response_devices = device_statuses.count ("No Response")
    cursor.close()
    connection.close()



    return render_template ("index.html" , 
    devices=devices,
    device_statuses=device_statuses,
    total_devices=total_devices,
    online_devices=online_devices,
    no_response_devices=no_response_devices
    )
# Add device to database
@app.route("/add_device", methods=["POST"])
def add_device():
    device_name  = request.form["device_name"]
    ip_address = request.form ["ip_address"]

    connection = get_db_connection()
    cursor =connection.cursor()

    cursor. execute(
        "INSERT INTO devices (Device_name, IP_address) VALUES (%s, %s)",
        (device_name, ip_address)
    )
    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for("home"))


    # Delete device from database
@app.route("/delete-device/<int:device_id>", methods=["POST"])
def delete_device(device_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM devices WHERE id = %s",
        (device_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("home"))



    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)  
