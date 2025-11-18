from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, IntegerField, SelectField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange, EqualTo
import re

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=64)])
    email = StringField('Email', validators=[DataRequired(), Length(min=6, max=120)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Repeat password', validators=[DataRequired(), EqualTo('password', message='Пароли должны совпадать')])
    submit = SubmitField('Register')

class MovieForm(FlaskForm):
    title = StringField('Movie name', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[DataRequired()])
    genre = SelectField('Genre', choices=[
        ('', 'Select genre'),
        ('drama', 'Drama'),
        ('comedy', 'Comedy'),
        ('action', 'Action'),
        ('sci-fi', 'Sci-Fi'),
        ('horror', 'Horror'),
        ('romance', 'Romance'),
        ('thriller', 'Thriller'),
        ('detective', 'Detective'),
        ('documentary', 'Documentary')

    ], validators=[DataRequired()])
    year = IntegerField('Release date', validators=[DataRequired(), NumberRange(min=1900, max=2030)])
    director = StringField('Director', validators=[DataRequired(), Length(max=100)])
    poster = FileField('Cover', validators=[FileAllowed(['jpg', 'png', 'jpeg'], 'Only!')])
    submit = SubmitField('Add movie')

class RatingForm(FlaskForm):
    rating = SelectField('Rating', choices=[
        (1, '1 - Very bad'),
        (2, '2 - Bad'),
        (3, '3 - Okay'),
        (4, '4 - Good'),
        (5, '5 - Very good')
    ], validators=[DataRequired()], coerce=int)
    submit = SubmitField('Rate')