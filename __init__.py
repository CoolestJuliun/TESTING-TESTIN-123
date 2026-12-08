from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from os import path 
from flask_login import LoginManager

db = SQLAlchemy()
DB_NAME = "database.db"

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'todayismybrotherbirthday'
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}'
    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))



    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    from .models import User, Artist

    create_database(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    return app

def create_database(app):
    if not path.exists('website/' +DB_NAME):
        with app.app_context():
            db.create_all()
            seed_artists()
            print('Created Database & Seeded SONDR Artist!')
    else:
        with app.app_context():
            db.create_all()
            seed_artists()

def seed_artists():
    from .models import Artist

    sample_artists = [
        #New Underground Additions
        Artist(name="Che", genre="Hip-Hop", is_underground=True, similar_to="Playboi carti, Ken Carson, Destroy Lonnely", bio="Atlana rapper blending high-energy rage beats, punk-rock urgency, and expressive vocal shifts.", top_track="agenda", spotify_url="https://open.spotify.com/track/6B6VIuSzdsmk1BTgtPhFQD?si=2eece819ce324ad8"),
        Artist(name="OsamaSon", genre="Hip-Hop", is_underground=True, similar_to="Playboi Carti, Ken Carson, Yeat", bio="Known for his blown-out, high voltage ' flex musc' sound, heavy baselines, and restless under energy.", top_track="Just Score It", spotify_url="https://open.spotify.com/track/2AxMqRbs9U6JBJaS3GL5wx?si=cd770e3c76f348c6"),
        Artist(name="Nine Vicious", genre="Hip-Hop", is_underground=True, similar_to="Young Thug, Playboi Carti, Future", bio="Melodic, high-energy Atlanta trap and rage artist who built early momentum on SoundCloud.", top_track="U Fancy", spotify_url="https://open.spotify.com/track/6Zvctcw0Yuw3GOg1ISUwv1?si=d9fefbaa1f8c4f2e"),
        Artist(name="Pradabagshawty", genre="Hip-Hop", is_underground=True, similar_to="Playboi Carti, Young Thug, Travis Scott", bio="Atlanta-based artist emerging out of the modern underground wave with gritty street-infused trap.", top_track="Cash Cow", spotify_url="https://open.spotify.com/track/0oWF9r7SZBA6qnvN0TY5kf?si=09859a2de0744fcd"),
        Artist(name="Glock40Spaz", genre="Hip-Hop", is_underground=True, similar_to="Ken Carson, Yeat, Playboi Carti", bio="High-tempo underground artist leaning into aggressive synths and rowdy modern rap delivery.", top_track="Turbo", spotify_url="https://open.spotify.com/track/6XjFNwlrIBsrUXnQoPcbQN?si=98004f0a9d7347f5"),
        Artist(name="Tezzus", genre="Hip-Hop", is_underground=True, similar_to="Playboi Carti, Destroy Lonely, Travis Scott", bio="Atlanta-rooted rapper with heavy bass production, punchy flows, and cinematic underground visuals.", top_track="OUTRO", spotify_url="https://open.spotify.com/track/6bQ3p6JgDUZrJNdWfm7UVV?si=6d70fd0f7a2a494a" ),

         #Previous Seeded Artists
        Artist(name="Dijon", genre="R&B", is_underground=True, similar_to="Frank Ocean, Daniel Caesar, SZA", bio="Raw, lo-fi production with deeply emotional vocals and indie-folk textures.", top_track="The Dress", spotify_url="https://open.spotify.com/track/0YMe6PHRbeDcN7KJdCG0bW?si=276e4c2760824686"),
        Artist(name="berlioz", genre="Electronic", is_underground=True, similar_to="Kaytranada, Disclosure, Fred again..", bio="Fuses deep house grooves with classic jazz samples and warm basslines.", top_track="deep in it", spotify_url="https://open.spotify.com/track/6IoDmKMOqGMYwny9MjQ6dg?si=dca939605d534b26"),
        Artist(name="Q Marsden", genre="R&B", is_underground=True, similar_to="The Weeknd, Steve Lacy, Brent Faiyaz", bio="Retro-futuristic funk and falsetto-driven R&B from South Florida.", top_track="Take Me Where Your Heart Is", spotify_url="https://open.spotify.com/track/4EcoXZhvbU3qS7ORWUEcVI?si=08fdad6d87b84b71"),
        Artist(name="Raveena", genre="R&B", is_underground=True, similar_to="SZA, Kali Uchis, Jhené Aiko", bio="Lush, dreamy soul infused with South Asian instrumentation and meditative warmth.", top_track="If Only", spotify_url="https://open.spotify.com/track/4jyU03J2YOhRxgOHit2auK?si=d6a007775b774d0f"),
        Artist(name="redveil", genre="Hip-Hop", is_underground=True, similar_to="Tyler, The Creator, Kendrick Lamar, Earl Sweatshirt", bio="Self-produced, soul-sampled hip-hop with sharp lyricism and heavy low-end.", top_track="Weight", spotify_url="https://open.spotify.com/track/5sdkS8DXx8rXNLxbSos8GS?si=93725ff69bbb4e48"),
        Artist(name="MIKE", genre="Hip-Hop", is_underground=True, similar_to="Earl Sweatshirt, MF DOOM, J. Cole", bio="Pioneer of the NYC abstract/lo-fi rap movement with introspective bars.", top_track="Hunger", spotify_url="https://open.spotify.com/track/4NCWqyJW2460aGgt6YYAJt?si=a725723321fd4a0a"),
        Artist(name="Jean Dawson", genre="Alternative", is_underground=True, similar_to="Brockhampton, Kid Cudi, Playboi Carti", bio="Genre-blending punk-rap energy colliding with alternative rock hooks.", top_track="MENTHOL*", spotify_url="https://open.spotify.com/track/2nMTBUdxkdCZWo7n3upy1e?si=dece229a44ef4374"),
        Artist(name="Paris Texas", genre="Hip-Hop", is_underground=True, similar_to="Travis Scott, OutKast, N.E.R.D", bio="High-octane LA duo merging distortion-heavy rock guitars with trunk-rattling rap.", top_track="FORCE OF HABIT", spotify_url="https://open.spotify.com/track/5HxZVwYpdu1SgUvl411nZ6?si=6aed768c90bd46df"),
        Artist(name="Mk.gee", genre="Indie", is_underground=True, similar_to="Frank Ocean, Bon Iver, Dominic Fike", bio="Experimental, chorus-drenched guitar work paired with minimalist percussion.", top_track="Alesis", spotify_url="https://open.spotify.com/track/1fAaC0BVOACO5hmyiwIqAG?si=d3c765d371f34943"),
        Artist(name="Bakar", genre="Indie", is_underground=True, similar_to="Dominic Fike, Gorillaz, King Krule", bio="London-born storyteller blending post-punk grit with sun-soaked indie melodies.", top_track="Hell N Back", spotify_url="https://open.spotify.com/track/3NRql0A1Ef4RCvT473iqgD?si=ed509d06569e4e73"),
        Artist(name="Choker", genre="Alternative", is_underground=True, similar_to="Frank Ocean, Tyler, The Creator, Childish Gambino", bio="Shape-shifting bedroom pop and avant-garde soul with unexpected beat switches.", top_track="Juno", spotify_url="https://open.spotify.com/track/6OpU3cvY19M2hFxTbLKy5L?si=65bdfbd685d94404"),
        Artist(name="Remi Wolf", genre="Pop", is_underground=True, similar_to="Billie Eilish, Lorde, Charli xcx", bio="Maximalist, funky bedroom pop bursting with colorful vocals and chaotic energy.", top_track="Photo ID", spotify_url="https://open.spotify.com/track/0bhciG1J5Mn3aIfPjvHQIe?si=f8776dd8fc6440fb"),
        Artist(name="spill tab", genre="Pop", is_underground=True, similar_to="Clairo, PinkPantheress, Billie Eilish", bio="Bilingual French-Korean indie-pop switching effortlessly between whispering synth-pop and grunge.", top_track="Velcro", spotify_url="https://open.spotify.com/track/4jN6jgeKdFG7oBeXg3qC26?si=824655b77d104210")
    ]

    added = False
    for artist in sample_artists:
        existing = Artist.query.filter_by(name=artist.name).first()
        if not existing:
            db.session.add(artist)
            added = True

    if added:
        db.session.commit()