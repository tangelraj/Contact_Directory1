from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Email, Regexp

phone_re = r'^\+?\d{10,15}$'  # optional leading +, 10-15 digits total

class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=150)])
    phone = StringField("Phone", validators=[
        DataRequired(),
        Regexp(phone_re, message="Enter a valid phone number (10-15 digits, optional leading +)")
    ])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=150)])
    address = TextAreaField("Address", validators=[Length(max=1000)])
    submit = SubmitField("Save")

class DeleteForm(FlaskForm):
    submit = SubmitField("Delete")
