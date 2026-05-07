from flask import Flask, session, redirect, url_for, request, render_template, current_app, Blueprint
from flask_mail import Mail, Message
from models import Online_Shop, Member, Order_History, Order_Items  # 商品を表示するため
from database import db
from extensions import mail



# インスタンス生成
online_bp = Blueprint('online_app', __name__)

online_bp.secret_key = 'your_secret_key'

@online_bp.route('/online')
def public_online():
# ****************追加********************************
# DBから商品データをすべて取得し、「items」に入れる
    items = Online_Shop.query.all()
    # render_templateの第2引数で、HTML側の「items」という変数にデータを渡す
    return render_template('public/online.html', items=items)


@online_bp.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    item_id = request.form.get('item_id')
    if 'cart' not in session:
        session['cart'] = {}
    cart = session['cart']
    if item_id in cart:        
        cart[item_id] += 1
    else:
        cart[item_id] = 1

    session['cart'] = cart

    return redirect(url_for('online_app.view_cart'))

@online_bp.route('/cart')
def view_cart():
    cart = session.get('cart', {})
    cart_items = []

    for item_name, quantity in cart.items():
        item = Online_Shop.query.get(item_name)

        if item:
            cart_items.append({
                'id': item.id,
                'name': item.item_name,
                'price': item.price,
                'quantity': quantity,
                'subtotal': item.price * quantity
            })

    return render_template('public/online_cart.html', cart_items=cart_items)

@online_bp.route('/update_cart', methods=['POST'])
def update_cart():
    item_id = str(request.form.get('item_id'))
    action = request.form.get('action')

    cart = session.get('cart', {})

    if item_id in cart:
        if action == 'plus':
            cart[item_id] += 1
        elif action == 'minus':
            cart[item_id] -= 1

            if cart[item_id] <= 0:
                del cart[item_id]

    session['cart'] = cart

    return redirect(url_for('online_app.view_cart'))

@online_bp.route('/confirm', methods=['POST'])
def confirm():
    session['customer'] = {
        'name': request.form.get('name'),
        'zip': request.form.get('zip'),
        'mail': request.form.get('mail'),
        'address': request.form.get('address'),
        'tel': request.form.get('tel')
    }

    cart = session.get('cart', {})
    cart_items = []

    for item_id, quantity in cart.items():
        item = Online_Shop.query.get(item_id)

        if item:
            cart_items.append({
                'item_name': item.item_name,
                'quantity': quantity
            })

    return render_template('public/online_result.html', cart_items=cart_items, customer=session['customer'])

@online_bp.route('/complete', methods=['POST'])
def complete():
    cart = session.get('cart', {})
    customer = session.get('customer', {})
    email = customer.get('mail', {})

    if not email:
        return "メールアドレスが未入力です", 400

    total = 0
    order_lines = []

    for item_id, quantity in cart.items():
        item = Online_Shop.query.get(item_id)

        if item:
            subtotal = item.price * quantity
            total += subtotal
            order_lines.append(
                f"{item.item_name} × {quantity} = {subtotal}円"
            )

    order_text = "\n".join(order_lines)

    # 確認メールを送る
    msg = Message(
    subject='ご注文ありがとうございます',
    recipients=[customer.get('mail')],
    body=f"""
ご注文内容:
{order_text}
別途送料: 500円

振込先：〇〇銀行△△支店
口座番号：0123456

======== お客様情報 =========
お名前: {customer.get('name')}様
郵便番号: {customer.get('zip')}
住所: {customer.get('address')}
電話番号: {customer.get('tel')}

Fleur de Blé（フルール・ド・ブレ）
福岡県福岡市中央区平尾
"""
)
    mail.send(msg)

    # 店の代表メールに送る
    admin_msg = Message(
        subject='新規注文',
        recipients=[current_app.config['ADMIN_EMAIL']], # 代表メール
        body=order_text + str(customer) 
    )
    mail.send(admin_msg)

    session.clear()

    return render_template('public/online_thanks.html')

