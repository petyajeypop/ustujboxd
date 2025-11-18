import os
from flask import render_template, redirect, url_for, flash, request, abort, Blueprint
from flask_login import login_user, logout_user, current_user, login_required
from werkzeug.utils import secure_filename
from app import db
from app.models import User, Movie, Favorite, Rating
from app.forms import LoginForm, RegistrationForm, MovieForm, RatingForm

bp = Blueprint('main', __name__)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg', 'gif'}

@bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    genre = request.args.get('genre', '')
    search = request.args.get('search', '')
    sort = request.args.get('sort', 'newest')
    
    # Базовый запрос - ВСЕ фильмы
    movies_query = Movie.query
    
    # Фильтрация по жанру
    if genre:
        movies_query = movies_query.filter(Movie.genre == genre)
    
    # Поиск по названию  
    if search:
        movies_query = movies_query.filter(Movie.title.ilike(f'%{search}%'))
    
    # Сортировка
    if sort == 'title':
        movies_query = movies_query.order_by(Movie.title.asc())
    elif sort == 'oldest':
        movies_query = movies_query.order_by(Movie.year.asc())
    else:  # newest (по умолчанию)
        movies_query = movies_query.order_by(Movie.year.desc())
    
    # Пагинация
    movies = movies_query.paginate(page=page, per_page=12, error_out=False)
    
    # Получаем список жанров
    genres = db.session.query(Movie.genre).distinct().all()
    genres = [genre[0] for genre in genres if genre[0]]
    
    return render_template('index.html', 
                         movies=movies, 
                         genres=genres, 
                         selected_genre=genre, 
                         search_query=search)

@bp.route('/movie/<int:movie_id>')
def movie_detail(movie_id):
    movie = Movie.query.get_or_404(movie_id)
    rating_form = RatingForm()
    
    user_rating = None
    if current_user.is_authenticated:
        user_rating = Rating.query.filter_by(
            user_id=current_user.id, 
            movie_id=movie_id
        ).first()
    
    return render_template('movie_detail.html', movie=movie, 
                         rating_form=rating_form, user_rating=user_rating)

@bp.route('/add_movie', methods=['GET', 'POST'])
@login_required
def add_movie():
    form = MovieForm()
    if form.validate_on_submit():
        movie = Movie(
            title=form.title.data,
            description=form.description.data,
            genre=form.genre.data,
            year=form.year.data,
            director=form.director.data
        )
        
        if form.poster.data:
            file = form.poster.data
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                os.makedirs('app/static/images/posters', exist_ok=True)
                file_path = os.path.join('app/static/images/posters', filename)
                file.save(file_path)
                movie.poster = f'images/posters/{filename}'
        
        db.session.add(movie)
        db.session.commit()
        flash('Movie added succesful!', 'success')
        return redirect(url_for('main.index'))
    
    return render_template('add_movie.html', form=form)

@bp.route('/rate_movie/<int:movie_id>', methods=['POST'])
@login_required
def rate_movie(movie_id):
    form = RatingForm()
    if form.validate_on_submit():
        rating = Rating.query.filter_by(
            user_id=current_user.id, 
            movie_id=movie_id
        ).first()
        
        if rating:
            rating.rating = form.rating.data
        else:
            rating = Rating(
                user_id=current_user.id,
                movie_id=movie_id,
                rating=form.rating.data
            )
            db.session.add(rating)
        
        db.session.commit()
        flash('Your review saved!', 'success')
    
    return redirect(url_for('main.movie_detail', movie_id=movie_id))

@bp.route('/toggle_favorite/<int:movie_id>', methods=['POST'])
@login_required
def toggle_favorite(movie_id):
    favorite = Favorite.query.filter_by(
        user_id=current_user.id, 
        movie_id=movie_id
    ).first()
    
    if favorite:
        db.session.delete(favorite)
        flash('Movie removed from favorites', 'info')
    else:
        favorite = Favorite(user_id=current_user.id, movie_id=movie_id)
        db.session.add(favorite)
        flash('Movie added to favorites!', 'success')
    
    db.session.commit()
    return redirect(request.referrer or url_for('main.index'))

@bp.route('/favorites')
@login_required
def favorites():
    favorites = Favorite.query.filter_by(user_id=current_user.id).all()
    favorite_movies = [fav.movie for fav in favorites]
    return render_template('favorites.html', movies=favorite_movies)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            flash('You have successfully logged in!', 'success')
            return redirect(next_page or url_for('main.index'))
        else:
            flash('Wrong username or password', 'danger')
    
    return render_template('login.html', form=form)

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        import re
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, form.email.data):
            flash('Wrond email.', 'danger')
            return render_template('register.html', form=form)
        
        existing_user = User.query.filter_by(username=form.username.data).first()
        if existing_user:
            flash('This username already used.', 'danger')
            return render_template('register.html', form=form)
        
        existing_email = User.query.filter_by(email=form.email.data).first()
        if existing_email:
            flash('This email already used.', 'danger')
            return render_template('register.html', form=form)
        
        if form.password.data != form.confirm_password.data:
            flash('зasswords dont match ', 'danger')
            return render_template('register.html', form=form)
        
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Registration was successful! You can now login.', 'success')
        return redirect(url_for('main.login'))
    
    return render_template('register.html', form=form)

@bp.route('/logout')
def logout():
    logout_user()
    flash('You are logged out.', 'info')
    return redirect(url_for('main.index'))

@bp.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@bp.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500