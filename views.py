from urllib.parse import quote
import requests
from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from sqlalchemy import or_, func
from .models import Artist
from . import db

views = Blueprint('views', __name__)

GENRES = ["All", "Hip-Hop", "R&B", "Indie", "Alternative", "Electronic", "Pop", "Rock", "Jazz", "Soul"]


def artist_exists_online(artist_name):
    """Checks iTunes Search API (no API key needed) to verify the artist exists."""
    try:
        resp = requests.get(
            "https://itunes.apple.com/search",
            params={"term": artist_name, "entity": "musicArtist", "limit": 1},
            timeout=4
        )
        data = resp.json()
        return data.get("resultCount", 0) > 0
    except requests.RequestException:
        # Allow submission if the external lookup service is unreachable
        return True


@views.route('/', methods=['GET'])
@login_required
def home():
    search_query = request.args.get('q', '').strip()
    selected_genres = [
        g.strip() for g in request.args.getlist('genre')
        if g.strip() and g.strip() != 'All'
    ]

    query = Artist.query.filter_by(is_underground=True)

    # Filter by any selected genres (works on its own or together with a search query)
    if selected_genres:
        lowered_genres = [g.lower() for g in selected_genres]
        query = query.filter(func.lower(Artist.genre).in_(lowered_genres))

    # Filter by similar mainstream artist, underground artist name, or bio
    if search_query:
        search_pattern = f"%{search_query}%"
        query = query.filter(
            or_(
                Artist.similar_to.ilike(search_pattern),
                Artist.name.ilike(search_pattern),
                Artist.bio.ilike(search_pattern)
            )
        )

    artists = query.order_by(Artist.name.asc()).all()

    return render_template(
        "home.html",
        user=current_user,
        artists=artists,
        genres=GENRES,
        selected_genres=selected_genres,
        search_query=search_query
    )


@views.route('/submit', methods=['POST'])
@login_required
def submit_artist():
    name = request.form.get('name', '').strip()
    genre = request.form.get('genre', '').strip()
    similar_to = request.form.get('similar_to', '').strip()
    top_track = request.form.get('top_track', '').strip()
    bio = request.form.get('bio', '').strip()
    spotify_url = request.form.get('spotify_url', '').strip()

    if not name or not genre or not similar_to:
        flash('Artist name, genre, and mainstream comparison are required.', category='error')
        return redirect(url_for('views.home'))

    existing = Artist.query.filter(Artist.name.ilike(name)).first()
    if existing:
        flash(f'{existing.name} is already on SONDR!', category='error')
        return redirect(url_for('views.home'))

    if not spotify_url:
        if top_track and top_track != "N/A":
            search_term = f"{name} {top_track}"
        else:
            search_term = name
        spotify_url = f"https://open.spotify.com/search/{quote(search_term)}"

    new_artist = Artist(
        name=name,
        genre=genre,
        is_underground=True,
        similar_to=similar_to,
        top_track=top_track or "N/A",
        bio=bio or "Community submitted underground artist.",
        spotify_url=spotify_url
    )
    db.session.add(new_artist)
    db.session.commit()
    flash(f'{name} added to SONDR!', category='success')
    return redirect(url_for('views.home'))