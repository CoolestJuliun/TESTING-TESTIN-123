from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func


class Artist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    genre = db.Column(db.String(50), nullable=False)
    is_underground = db.Column(db.Boolean, default=True)
    similar_to = db.Column(db.String(300))
    bio = db.Column(db.String(500))
    top_track = db.Column(db.String(150))
    spotify_url = db.Column(db.String(300))
    created_art = db.Column(db.DateTime(timezone=True), default=func.now())




class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))
    first_Name = db.Column(db.String(150))