from flask_wtf import FlaskForm
from wtforms import EmailField, PasswordField, StringField, TextAreaField
from wtforms.validators import URL, DataRequired, Length, Optional


class BookmarkForm(FlaskForm):
    url = StringField("URL", validators=[DataRequired(), URL()])
    title = StringField("Title", validators=[DataRequired(), Length(max=200)])
    notes = TextAreaField("Notes", validators=[Optional(), Length(max=1000)])


class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Length(max=254)])
    password = PasswordField("Password", validators=[DataRequired()])


class RegisterForm(LoginForm):
    password = PasswordField("Password", [DataRequired(), Length(min=8)])
