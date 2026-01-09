from flask import Flask, jsonify
from flaskext.mysql import MySQL

app = Flask(__name__)

# MySQL配置
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'password'
app.config['MYSQL_DATABASE_DB'] = 'dockerstudy'
app.config['MYSQL_DATABASE_HOST'] = 'db'

mysql = MySQL()
mysql.init_app(app)

@app.route('/api/')
def hello():
    return jsonify(message='Hello from Flask!')

@app.route('/api/db')
def db_test():
    try:
        conn = mysql.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT 1')
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return jsonify(message='Database connection successful!', result=result[0])
    except Exception as e:
        return jsonify(error=str(e)), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
