import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, current_app
from werkzeug.utils import secure_filename
from models import Online_Shop
from flask import Blueprint
from database import db

# =======================================
# インスタンス生成
# =======================================
items_bp = Blueprint('views_admin_items', __name__)


# =======================================
# ルーティング
# =======================================
# 商品一覧
@items_bp.route('/admin/shop/list')
def item_list():
    # DBから商品リストを取得 
    item_list_data = Online_Shop.query.all()
    return render_template('admin/shop/list.html', items=item_list_data)

# 新規登録
@items_bp.route('/admin/shop/create', methods=['GET', 'POST'])
def item_create():
    if request.method == 'POST':
        img_path = ""

        # フォームからデータを受け取る
        name = request.form.get('item_name')
        desc = request.form.get('item_desc')
        price = int(request.form.get('price', 0))
        stock = int(request.form.get('stock', 0))
        
        # 画像ファイルの取得
        file = request.files.get('item_image')

        # 画像は必須なので、選択されていない場合はエラーを返す
        if not file or file.filename == '':
            return "画像を選択してください（必須です）", 400
        
        # 画像の保存処理
        filename = secure_filename(file.filename)
        ext = os.path.splitext(filename)[1]
        save_time = datetime.now().strftime('%Y%m%d%H%M%S')
        new_filename = f'item_{save_time}{ext}'

        # static/img フォルダが存在することを確認
        upload_dir = current_app.config['UPLOAD_FOLDER']
        if not os.path.exists(upload_dir):
            os.makedirs(upload_dir)

        upload_path = os.path.join(upload_dir, new_filename)
        file.save(upload_path)

        # データベースに保存するためのパス文字列
        img_path = f"img/{new_filename}"
        
        # 新しいデータを作成
        new_item = Online_Shop(
            item_name=name, 
            desc = desc,
            price=price, 
            stock=stock, 
            img_path=img_path     
        )

        # DBに保存
        db.session.add(new_item)
        db.session.commit()
        return redirect(url_for('views_admin_items.item_list')) # 登録後は一覧へ
    return render_template('admin/shop/create.html')

# 編集
@items_bp.route('/admin/shop/edit/<int:id>', methods=['GET', 'POST'])
def item_edit(id):
    # データベースからidに一致する商品を取得
    item = Online_Shop.query.get(id)
    if request.method == 'POST':
        # 更新処理
        item.item_name = request.form.get('item_name')
        item.desc = request.form.get('item_desc')
        item.price = request.form.get('price')
        item.stock = request.form.get('stock')
        
        # 画像が新しく選択された場合のみ更新
        file = request.files.get('item_image')

        if file and file.filename != '':
            # 拡張子を抽出
            ext = os.path.splitext(file.filename)[1]
            # 商品IDを画像ファイル名にする
            save_time = datetime.now().strftime('%Y%m%d%H%M%S')
            new_filename = f'item_{item.id}_{save_time}{ext}'
            file.save(os.path.join('static', 'img', new_filename))
            item.img_path = f"img/{new_filename}"

        # 3. 保存して一覧に戻る
        db.session.commit()
        return redirect(url_for('views_admin_items.item_list'))
    
    # GETのときは編集画面を表示（今のデータを渡す）
    return render_template('admin/shop/edit.html', item=item)
