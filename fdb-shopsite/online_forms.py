from wtforms import Form
from wtforms.fields import (
    StringField, EmailField, SubmitField
)

from wtforms.validators import(
    DataRequired, Email
)

# ユーザー情報クラス
class Online(Form):
    name = StringField('名前：', validators=[DataRequired('名前は必須入力です')],
                       render_kw={"placeholder": "(例)山田 太郎"})
    address_num = StringField('郵便番号:', validators=[DataRequired('郵便番号は必須入力です')], render_kw={"placeholder": "(例)0000000"} )
    address = StringField('住所：', validators=[DataRequired('住所は必須入力です')], render_kw={"placeholder": "(例)福岡県福岡市中央区平尾〇〇-〇〇"})
    tel = StringField('電話番号：', validators=[DataRequired('電話番号は必須入力です')], render_kw={"placeholder": "(例)08000000000"})
    email = EmailField('メールアドレス：', validators=[Email('メールアドレスのフォーマットではありません'), DataRequired('メールアドレスは必須入力です')] )
    submit = SubmitField('確認')