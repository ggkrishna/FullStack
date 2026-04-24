from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Handles GET and POST requests to the root URL.
    
    For GET requests, it displays the form.
    For POST requests, it processes the form data and displays a greeting.
    """
    if request.method == 'GET':
        return render_template('form.html')  # Display the form
    elif request.method == 'POST':
        name = request.form.get('name')  # Get the name from the form
        email = request.form.get('email') # get the email from the form
        if name:
            return f"<html><body><h1>Hello, {name}!</h1><p>Thanks for submitting your information. We have received your email as {email}</p></body></html>"
        else:
            return "<html><body><h1>Please provide your name.</h1></body></html>"
    else:
        return "Method not allowed", 405

if __name__ == '__main__':
    app.run(debug=True)