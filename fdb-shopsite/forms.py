from wtforms import Form
from wtforms.fields import (
    StringField, TextAreaField, EmailField, RadioField, SubmitField, IntegerField
)

from wtforms.validators import(
    DataRequired, Email
)

# formクラス
# ユーザー情報クラス
class Contact(Form):
    name = StringField('名前：', validators=[DataRequired('名前は必須入力です')],
                       render_kw={"placeholder": "(例)山田 太郎"})
    email = EmailField('メールアドレス：', validators=[Email('メールアドレスのフォーマットではありません')])
    subject = RadioField('問合せ項目', choices=[('商品や店舗についてご質問やご意見・ご要望'), ('採用について'), ('事業に関するご相談について'), ('その他')], validators=[DataRequired('どれか１つを選択してください')])
    detail = TextAreaField('お問合せ内容：', validators=[DataRequired('お問合せ内容を入力してください')])
    submit = SubmitField('送信')