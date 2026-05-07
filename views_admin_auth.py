from flask import Flask, session, render_template, request, redirect, url_for
from flask import Blueprint

auth_bp = Blueprint('views_admin_auth', __name__)

auth_bp.secret_key = 'secret_key'

# ルーティング
from admin_forms import Login

# Contact情報の入力画面
# ログイン画面
@auth_bp.route('/login', methods=['GET', 'POST'])
def master():
    form = Login(request.form)
    # POST
    if request.method == 'POST' and form.validate():
        session['login'] = True
        return redirect(url_for('views_admin_auth.admin_top'))
    return render_template('admin/login.html', form=form)

# 管理画面トップ
@auth_bp.route('/admin/top')
def admin_top():
    if not session.get('login'):
        return redirect(url_for('views_admin_auth.master'))
    return render_template('admin/admin_top.html')

# shop管理画面
@auth_bp.route('/shop/list')
def shop():
    if not session.get('login'):
        return redirect(url_for('views_admin_auth.master'))
    return render_template('admin/shop/list.html')

@auth_bp.route('/info/list')
def info():
    if not session.get('login'):
        return redirect(url_for('views_admin_auth.master'))
    return render_template('admin/info/list.html')

