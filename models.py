from database import db
from datetime import datetime

# 通販テーブル
class Online_Shop(db.Model):
    __tablename__ = 'online_shop'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True) # id
    item_name = db.Column(db.String(100), nullable=False) # 商品名
    desc = db.Column(db.Text, nullable=False) # 商品説明
    price = db.Column(db.Integer, nullable=False) # 価格
# ***修正：stockのString(200)→Integer、default=0追加***************************************************
    stock = db.Column(db.Integer, nullable=False, default=0) # 在庫
    img_path = db.Column(db.String(255), nullable=False) # 画像パス
# **************************追加***************************************************
    # Boolean型（True = 公開, False = 非公開）を追加。デフォルトは公開(True)にする
    # is_public = db.Column(db.Boolean, default=True)
    # SoldOut表示用
    @property
    def is_soldout(self):
        return self.stock <= 0
# *********************************************************************************
# リレーション
# 注文内容テーブル
    o_items = db.relationship("Order_Items", back_populates = "o_shop")

# インフォメーションテーブル
class Information(db.Model):
    __tablename__ = 'information'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True) # id
    date = db.Column(db.DateTime, default=datetime.now) # 投稿日
    deadline = db.Column(db.DateTime, nullable=True) # 期限
    title = db.Column(db.String(200), nullable=False) # タイトル
    content = db.Column(db.Text, nullable=False) # 本文
    img_path = db.Column(db.String(255), nullable=True) # 画像パス


"""
# 管理者テーブル
class Admin_Data(db.Model):
    __tablename__ = 'admin_data'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True) # id
    name = db.Column(db.String(200), nullable=False) # 名前
    password = db.Column(db.String(100), nullable=False) # パスワード
"""

################################################
# 注文用
################################################
# 会員情報テーブル
class Member(db.Model):
    __tablename__ = 'member'
    member_no = db.Column(db.Integer, primary_key=True, autoincrement=True) # 会員番号
    member_name = db.Column(db.String(100), nullable=False) # 名前
    kana_name = db.Column(db.String(100), nullable=False) # フリガナ
    post_code = db.Column(db.String(10), nullable=False) # 郵便番号
    address = db.Column(db.String(200), nullable=False) # 住所
    tel = db.Column(db.String(20), nullable=False) # 電話番号
    mail = db.Column(db.String(200), nullable=False) # メールアドレス
    password = db.Column(db.String(100), nullable=False) # パスワード
    reg_date = db.Column(db.DateTime, default=datetime.now) # 登録日時
    # リレーション
    # 注文履歴テーブル
    o_history = db.relationship("Order_History", back_populates = "o_member")

# 注文履歴テーブル
class Order_History(db.Model):
    __tablename__ = 'order_history'
    order_num = db.Column(db.Integer, primary_key=True, autoincrement=True) # 注文番号
    member_no = db.Column(db.Integer, db.ForeignKey('member.member_no'), nullable=False) # 会員番号
    order_date = db.Column(db.DateTime, default=datetime.now) # 注文日時
    # リレーション
    # 会員情報テーブル
    o_member = db.relationship("Member", back_populates = "o_history")
    # 注文内容テーブル
    fk_items = db.relationship("Order_Items", back_populates = "fk_history")

# 注文内容テーブル
class Order_Items(db.Model):
    __tablename__ = 'order_items'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True) # id
    order_num = db.Column(db.Integer, db.ForeignKey('order_history.order_num'), nullable=False) # 注文番号
    item_id = db.Column(db.Integer, db.ForeignKey('online_shop.id'), nullable=False) # 商品id
    order_qty = db.Column(db.Integer, nullable=False)
    # 通販テーブル
    o_shop = db.relationship("Online_Shop", back_populates = "o_items")
    # 注文履歴テーブル
    fk_history = db.relationship("Order_History", back_populates = "fk_items")