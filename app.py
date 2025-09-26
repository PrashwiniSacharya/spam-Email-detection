from flask import Flask,render_template,url_for,request,redirect
import pickle
import joblib

filename = 'pickle.pkl'
clf = pickle.load(open(filename, 'rb'))
cv=pickle.load(open('tranform.pkl','rb'))
app = Flask(__name__)
with open('pickle.pkl','rb') as model_file:
    model=pickle.load(model_file)
users = {'user1': 'password1', 'user2': 'password2'}
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/service')
def sevice():
     return render_template('service.html')



# @app.route('/login')
# def login():
#     return render_template('login.html')

@app.route('/detect')
def detect():
    return render_template('detect.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username not in users:
            users[username] = password
            return redirect(url_for('login'))
        else:
            error = 'Username already exists!'
            return render_template('register.html', error=error)
    return render_template('register.html', error=error)

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None  # Initialize error variable with None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            return redirect(url_for('index'))
        else:
            error = 'Invalid username or password. Please try again.'
    return render_template('login.html', error=error)


@app.route('/predict',methods=['POST'])
def predict():
	if request.method == 'POST':
		message = request.form['message']
		data = [message]
		vect = cv.transform(data).toarray()
		my_prediction = clf.predict(vect)
	return render_template('service.html',prediction = my_prediction)

if __name__ == '__main__':
	app.run(debug=True)