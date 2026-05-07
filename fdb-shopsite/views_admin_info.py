import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.exceptions import NotFound
from werkzeug.utils import secure_filename
from database import db
from models import Information
from flask import Blueprint

# =======================================
# インスタンス生成
# =======================================
info_bp = Blueprint('views_admin_info', __name__)

# =======================================
# ルーティング
# =======================================
@info_bp.route('/admin/info/list')
def info_list():
    # DBから商品リストを取得 
    infos = Information.query.all()
    return render_template('admin/info/list.html', infos=infos)


# 新規登録
@info_bp.route('/admin/info/create', methods=['GET', 'POST'])
def info_create():
    if request.method == 'POST':
        # フォームからデータを受け取る
        date = request.form.get('date')
        
        deadline = request.form.get('deadline')
        # 文字列があれば変換、なければ None にする
        deadline = datetime.strptime(deadline, '%Y-%m-%d') if deadline else None
        
        title = request.form.get('title')
        content = request.form.get('content')

        # デフォルトは画像無し
        img_path = None
        # 画像ファイルの取得
        file = request.files.get('info_image')
        filename = ""
        if file and file.filename != '':
            # ファイル名を安全な形式に変換（例: "my photo.png" -> "my_photo.png"）
            filename = secure_filename(file.filename)
            # 拡張子を抽出
            ext = os.path.splitext(file.filename)[1]
            # 商品IDを画像ファイル名にする
            save_time = datetime.now().strftime('%Y%m%d%H%M%S')
            new_filename = f'info_{save_time}{ext}'
            # 保存先パス
            upload_path = os.path.join('static', 'img', new_filename)
            file.save(upload_path)
            img_path = f"img/{new_filename}"

        # 新しいデータを作成
        new_info = Information(
            date = date,
            deadline = deadline,
            title = title, 
            content = content, 
            img_path=img_path     
        )
        # DBに保存
        db.session.add(new_info)
        db.session.commit()
        return redirect(url_for('views_admin_info.info_list')) # 登録後は一覧へ
    return render_template('admin/info/create.html')

# 編集
@info_bp.route('/admin/info/edit/<int:id>', methods=['GET', 'POST'])
def info_edit(id):
    # データベースからidに一致するお知らせを取得
    info = Information.query.get(id)
    if request.method == 'POST':
        # 更新処理
        info.deadline = request.form.get('deadline') 
        if info.deadline:
            # 文字列をdatetimeオブジェクトに変換
            info.deadline = datetime.strptime(info.deadline, '%Y-%m-%d')
        else:
            # 空欄ならNone（NULL）を許可する
            info.deadline = None


        info.title = request.form.get('title')
        info.content = request.form.get('content')        
        
        # 画像が新しく選択された場合のみ更新
        file = request.files.get('info_image')

        if file and file.filename != '':
            # 拡張子を抽出
            ext = os.path.splitext(file.filename)[1]
            # お知らせIDを画像ファイル名にする
            save_time = datetime.now().strftime('%Y%m%d%H%M%S')
            new_filename = f'info_{info.id}_{save_time}{ext}'
            file.save(os.path.join('static', 'img', new_filename))
            info.img_path = f"img/{new_filename}"

        # 3. 保存して一覧に戻る
        db.session.commit()
        return redirect(url_for('views_admin_info.info_list'))
    
    # GETのときは編集画面を表示（今のデータを渡す）
    return render_template('admin/info/edit.html', info=info)
