from wtforms import Form
from wtforms.fields import PasswordField, SubmitField
from wtforms.validators import DataRequired, ValidationError
from flask import current_app, request

class Login(Form):
    password = PasswordField('パスワード：', 
                            validators=[DataRequired('必須入力です')])
    submit = SubmitField('ログイン')

    def validate_password(form, field):
        if not authenticate(field.data):
            raise ValidationError('パスワードが違います')

from config import Config
# 認証処理（ここがポイント）
def authenticate(password):
    return password == Config.ADMIN_PASSWORD