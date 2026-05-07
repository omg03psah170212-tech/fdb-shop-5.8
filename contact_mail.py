from flask import Flask, session, redirect, url_for, request, render_template, current_app, Blueprint
from flask_mail import Mail, Message
from forms import Contact
from extensions import mail


contact_bp = Blueprint('contact_mail', __name__)

# app.pyから後で流し込まれる
# mail = None
mail = Mail()

# 入力画面 & 確認画面の表示
@contact_bp.route('/contact', methods=['GET', 'POST'])
def public_contact():
    form = Contact(request.form)
    if request.method == 'POST' and form.validate():
        # POSTでバリデーションOKなら、メールを送らずに「確認画面」を表示
        return render_template('public/contact_result.html', form=form)
    
    return render_template('public/contact.html', form=form)


# 実際の送信処理
@contact_bp.route('/contact/send', methods=['POST'])
def send_message():
    form = Contact(request.form)
    if form.validate():
            body_content = f"""
名前: {form.name.data}
メール: {form.email.data}
件名: {form.subject.data}
内容: {form.detail.data}
"""
            try:
                # 1. 管理者（お店側）への通知メール
                admin_msg = Message(
                    subject="【HP問い合わせ】" + form.subject.data,
                    recipients=[current_app.config['ADMIN_EMAIL']], # 設定ファイルにある管理用アドレス
                    body=body_content
                )
                mail.send(admin_msg)

                # 2. ユーザーへの自動返信メール（必要であれば）
                user_msg = Message(
                    subject="お問い合わせを受け付けました",
                    recipients=[form.email.data], # ユーザーが入力したアドレス
                    body="お問い合わせありがとうございます。以下の内容で承りました。\n" + body_content
                )
                mail.send(user_msg)

                session.clear()
                return render_template('public/contact_thanks.html')

            except Exception as e:
                # エラー内容をログに出力するか、詳細を表示
                return f"送信失敗: {e}"
    return render_template('public/contact.html', form=form)