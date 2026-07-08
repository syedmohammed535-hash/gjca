from flask import Flask, request, render_template
import requests # Yeh tool data internet par bhejne ke liye chahiye

app = Flask(__name__)

# KAHAN LAGANA HAI: Jo URL tumku Google se mili, woh yahan paste karo quotes ke andar
GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbwbDebfBxSxf-cV3iTHUln7iJbxuQi8IiG1RG6zv2_ENQXoJ1ZhO8eY8N7X3cE_wBrr/exec"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit_form():
    # HTML se data nikalna
    form_data = {
        'full_name': request.form.get('full_name'),
        'father_name': request.form.get('father_name'),
        'dob': request.form.get('dob'),
        'address': request.form.get('address'),
        'gender': request.form.get('gender'),
        'second_language': request.form.get('second_language'),
        'mobile': request.form.get('mobile'),
        'email': request.form.get('email'),
        'stream': request.form.get('stream'),
        'ssc_marks': request.form.get('ssc_marks')
    }
    
    # Data ku Google Sheet me bhejna
    try:
        requests.post(GOOGLE_SCRIPT_URL, data=form_data)
    except Exception as e:
        print(f"Error sending to Google Sheets: {e}")
        
    return "<h1>Shukriya bhai! Admission Form ka data Google Sheet me save hogaya.</h1><a href='/'>Wapas jao</a>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)