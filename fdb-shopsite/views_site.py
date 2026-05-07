from flask import render_template, request, Blueprint
from models import Online_Shop, Information  # 商品とお知らせを表示するため
from forms import Contact

site_bp = Blueprint('views_site', __name__)

# 1.index
@site_bp.route('/')
def public_index():
    return render_template('public/index.html')

# 2.concept
@site_bp.route('/concept')
def public_concept():
    return render_template('public/concept.html')

# 3.menu
@site_bp.route('/menu')
def public_menu():
    return render_template('public/menu.html')

# 4.info
@site_bp.route('/info')
def public_info():
# ****************追加********************************
# DBから商品データをすべて取得し、「items」に入れる
    infos = Information.query.all() 
    
    # render_templateの第2引数で、HTML側の「items」という変数にデータを渡す
    return render_template('public/info.html', infos=infos)

# ***************************************************

# 5.access
@site_bp.route('/access')
def public_access():
    return render_template('public/access.html')

"""
# contact関連
# 6.contact
@site_bp.route('/contact', methods=['GET', 'POST'])
def public_contact():
    form = Contact(request.form)
    if request.method == 'POST' and form.validate():
        return render_template('public/contact_result.html', form=form)
    return render_template('public/contact.html', form=form)

# 7.result
@site_bp.route('/contact/result')
def public_contact_result():
    return render_template('public/contact_result.html')

# 8.thanks
@site_bp.route('/contact/thanks')
def public_thanks():
    return render_template('public/contact_thanks.html')
"""

# online関連
# 9.online
@site_bp.route('/online')
def public_online():
# ****************追加********************************
# DBから商品データをすべて取得し、「items」に入れる
    items = Online_Shop.query.all() 
    
    # render_templateの第2引数で、HTML側の「items」という変数にデータを渡す
    return render_template('public/online.html', items=items)

# ***************************************************

"""
# 10.cart
@site_bp.route('/online/cart')
def public_online_cart():
    return render_template('public/online_cart.html')

# 11.result
@site_bp.route('/tuuhan/result')
def public_online_result():
    return render_template('public/online_result.html')

# 12.thanks
@site_bp.route('/online/thanks')
def public_online_thanks():
    return render_template('public/online_thanks.html')
"""
