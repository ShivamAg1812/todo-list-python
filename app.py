from flask import Flask, render_template,request,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
app= Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///data_ex.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))

    def __repr__(self):
        return f"{self.id}--{self.name}--{self.email}"

@app.route("/" , methods=["GET","POST"])
def home():
    # exmpl=User(name="alpha",email="alpha23@gmail.com")
    if request.method == "POST":
        name_ex=request.form["name"]
        email_ex=request.form["email"]
        exmpl=User(name=name_ex,email=email_ex)
        db.session.add(exmpl)
        db.session.commit()
        return redirect(url_for("home"))
    all_ex = User.query.all()
    return render_template('index.html', all_ex = all_ex)

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    if request.method=='POST':
        name_ex = request.form['name']
        email_ex = request.form['email']
        update_ex= User.query.filter_by(id=id).first()
        update_ex.name = name_ex
        update_ex.email = email_ex
        db.session.add(update_ex)
        db.session.commit()
        return redirect("/")
        
    update_ex = User.query.filter_by(id=id).first()
    return render_template('update.html', update_ex=update_ex)

@app.route('/delete/<int:id>')
def delete(id):
    del_ex = User.query.filter_by(id=id).first()
    print(del_ex)
    db.session.delete(del_ex)
    db.session.commit()
    return redirect("/")
@app.route("/product")
def product():
    return "<p>Hello,humans !</p>"
@app.route("/show")
def show():
    all_ex = User.query.all()
    print(all_ex)
    return "all db content printed"
if __name__=="__main__":
    app.run(debug=True,port=8000)
