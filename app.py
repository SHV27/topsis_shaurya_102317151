import os
import smtplib
from email.message import EmailMessage
from flask import Flask, request, send_file
import pandas as pd
import numpy as np

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --- 1. THE LOGIC (Same as your package) ---
def calculate_topsis(file_path, weights, impacts):
    df = pd.read_csv(file_path)
    # Validate columns
    if df.shape[1] < 3:
        raise Exception("Input file must contain three or more columns.")
    
    # Prep data
    data = df.iloc[:, 1:].values.astype(float)
    w = [float(x) for x in weights.split(',')]
    im = impacts.split(',')
    
    # Check lengths
    if len(w) != data.shape[1] or len(im) != data.shape[1]:
        raise Exception("Number of weights/impacts must match number of columns.")

    # TOPSIS Math
    rss = np.sqrt(np.sum(data**2, axis=0))
    normalized = data / rss
    weighted = normalized * w
    
    best, worst = [], []
    for i in range(len(im)):
        if im[i] == '+':
            best.append(np.max(weighted[:, i]))
            worst.append(np.min(weighted[:, i]))
        else:
            best.append(np.min(weighted[:, i]))
            worst.append(np.max(weighted[:, i]))
            
    s_plus = np.sqrt(np.sum((weighted - best)**2, axis=1))
    s_minus = np.sqrt(np.sum((weighted - worst)**2, axis=1))
    
    # Avoid division by zero
    total_s = s_plus + s_minus
    score = np.divide(s_minus, total_s, out=np.zeros_like(s_minus), where=total_s!=0)
    
    df['Topsis Score'] = score
    df['Rank'] = df['Topsis Score'].rank(ascending=False)
    
    result_path = os.path.join(UPLOAD_FOLDER, 'result.csv')
    df.to_csv(result_path, index=False)
    return result_path
    
# --- 2. EMAIL FUNCTION (Optional - requires App Password) ---
def send_email(user_email, file_path):
    # --- ENTER YOUR DETAILS HERE IF YOU WANT EMAIL TO WORK ---
    SENDER_EMAIL = "shaurya.verma2705@gmail.com"
    APP_PASSWORD = "kzxkmhqbpezgsqgs" 
    # -------------------------------------------------------
    
    if "YOUR_EMAIL" in SENDER_EMAIL:
        return "Email not configured (Skipping)."

    msg = EmailMessage()
    msg['Subject'] = 'TOPSIS Result'
    msg['From'] = SENDER_EMAIL
    msg['To'] = user_email
    msg.set_content('Please find your TOPSIS result attached.')

    with open(file_path, 'rb') as f:
        file_data = f.read()
        file_name = "result.csv"
    
    msg.add_attachment(file_data, maintype='application', subtype='octet-stream', filename=file_name)

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(SENDER_EMAIL, APP_PASSWORD)
        smtp.send_message(msg)
    return "Email sent successfully!"

# --- 3. THE WEBSITE INTERFACE ---
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Topsis Web Service</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 40px auto; padding: 20px; border: 1px solid #ccc; border-radius: 10px; }
        input[type=text], input[type=email], input[type=file] { width: 100%; margin: 10px 0; padding: 8px; }
        input[type=submit] { background-color: #4CAF50; color: white; padding: 10px 20px; border: none; cursor: pointer; }
        .error { color: red; }
        .success { color: green; }
    </style>
</head>
<body>
    <h2>TOPSIS Calculator</h2>
    <form method="post" enctype="multipart/form-data">
        <label>Upload CSV File:</label>
        <input type="file" name="file" required>
        
        <label>Weights (comma separated, e.g., 1,1,1,1):</label>
        <input type="text" name="weights" required>
        
        <label>Impacts (comma separated, e.g., +,+,-,+):</label>
        <input type="text" name="impacts" required>
        
        <label>Email ID (Results will be sent here):</label>
        <input type="email" name="email" required>
        
        <input type="submit" value="Submit">
    </form>
    
    {% if message %}
        <br>
        <div class="{{ msg_type }}">
            <strong>{{ message }}</strong>
            {% if download_link %}
                <br><br>
                <a href="/download">Download Result File Directly</a>
            {% endif %}
        </div>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            # 1. Get inputs
            file = request.files['file']
            weights = request.form['weights']
            impacts = request.form['impacts']
            email = request.form['email']
            
            if not file: return "No file uploaded"
            
            # 2. Save and Run Logic
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)
            
            result_path = calculate_topsis(filepath, weights, impacts)
            
            # 3. Try to Send Email
            email_status = "Email skipped (Password not set)."
            try:
                email_status = send_email(email, result_path)
            except Exception as e:
                email_status = f"Email failed: {str(e)}"
            
            return render_template_string(HTML_PAGE, message=f"Success! {email_status}", msg_type="success", download_link=True)
            
        except Exception as e:
            return render_template_string(HTML_PAGE, message=f"Error: {str(e)}", msg_type="error")

    return render_template_string(HTML_PAGE)

@app.route('/download')
def download():
    return send_file(os.path.join(UPLOAD_FOLDER, 'result.csv'), as_attachment=True)

if __name__ == '__main__':
    from flask import render_template_string
    app.run(debug=True, port=5000)