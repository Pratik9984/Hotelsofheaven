from flask import Flask, request, render_template
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

EMAIL_ADDRESS = 'hotelsofheaven@gmail.com'
EMAIL_PASSWORD = 'tqoa iysj bcvx dxrb'

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        msg = EmailMessage()
        msg['Subject'] = 'New Contact Form Message'
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = EMAIL_ADDRESS
        msg.set_content(f"Name: {name}\nEmail: {email}\nMessage:\n{message}")

        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                smtp.send_message(msg)
            return render_template('contact.html', success=True)
        except Exception as e:
            print("Email error:", e)
            return render_template('contact.html', error=True)

    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
