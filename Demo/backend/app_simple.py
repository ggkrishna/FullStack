from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask! from M.Sc HI"

@app.route('/html')
def return_html():
    html='''
    <!DOCTYPE html>
<html>
<head>
  <title>Simple Table Example</title>
</head>
<body>
  <table>
    <thead>
      <tr>
        <th>Name</th>
        <th>Age</th>
        <th>Email</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>John Doe</td>
        <td>25</td>
        <td>johndoe@example.com</td>
      </tr>
      <tr>
        <td>Jane Smith</td>
        <td>30</td>
        <td>janesmith@example.com</td>
      </tr>
      <tr>
        <td>Mike Johnson</td>
        <td>35</td>
        <td>mikejohnson@example.com</td>
      </tr>
    </tbody>
  </table>
</body>
</html>
    '''
    return html

@app.route('/dashboard')
def dashboard():
    # Replace with your dashboard logic
    # Example: Fetch data from an API, perform data processing, and return a response
    data = [10, 20, 30, 40, 50]
    return f"Dashboard data: {data}"

@app.route('/mul/<int:num1>/<int:num2>')
def test(num1,num2):
    return f"<html><h1>{num1*num2}</h1><html>"
@app.route('/add/<int:num1>/<int:num2>')
def test_add(num1,num2):
    return f"<html><h1>{num1+num2}</h1><html>"
    
if __name__ == '__main__':
    app.run(debug=True)
