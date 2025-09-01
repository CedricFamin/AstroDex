from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///astrodex.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Model
class AstroObject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    messier_number = db.Column(db.Integer, unique=True, default=0, nullable=False)
    ngc_ic = db.Column(db.String(50), default="", nullable=False)
    name = db.Column(db.String(120), default="", nullable=False)
    type = db.Column(db.String(50), default="", nullable=False)
    distance = db.Column(db.String(50), default="", nullable=False)            # keep as string for ranges
    constellation = db.Column(db.String(50), default="", nullable=False)
    magnitude = db.Column(db.String(20), default="", nullable=False)           # string, some have ~
    apparent_size = db.Column(db.String(50), default="", nullable=False)
    right_ascension = db.Column(db.String(20), default="", nullable=False)
    declination = db.Column(db.String(20), default="", nullable=False)
    image_filename = db.Column(db.String(120), default="", nullable=False)
    date_discovered = db.Column(db.String(50), default="", nullable=False)
    description = db.Column(db.Text, default="", nullable=False)
    notes = db.Column(db.Text, default="", nullable=False)

    def __repr__(self):
        return f"<AstroObject {self.name}>"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/catalog")
def catalog():
    # fetch all objects from DB
    objects = AstroObject.query.all()
    return render_template("catalog.html", objects=objects)

@app.route("/catalog/object/<int:object_id>/")
def object_detail(object_id):
    obj = AstroObject.query.get_or_404(object_id)
    return render_template("object_detail.html", object=obj)

@app.route("/upload")
def upload():
    return render_template("upload.html")

if __name__ == "__main__":
    app.run(debug=True)