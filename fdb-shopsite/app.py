from flask import Flask
from database import init_db, db
from extensions import mail
from config import Config
from models import Online_Shop, Information, Member, Order_History, Order_Items # 設計図を読み込む
from views_admin_auth import auth_bp
from views_admin_items import items_bp
from views_admin_info import info_bp
from views_site import site_bp
import online_app
import contact_mail


# 1.インスタンス生成
app = Flask(__name__)


# 2.config.py から設定を読み込む
app.config.from_object(Config)
# print(f"DEBUG: SENDER is {app.config.get('MAIL_DEFAULT_SENDER')}")

# 3.blueprintsでルーティングを読み込む
app.register_blueprint(auth_bp)
app.register_blueprint(items_bp)
app.register_blueprint(site_bp)
app.register_blueprint(info_bp)


# 4. Flaskとデータベースを紐付ける
init_db(app)

# 5. mailを紐づける
mail.init_app(app)
# blueprintsの登録
app.register_blueprint(online_app.online_bp)
app.register_blueprint(contact_mail.contact_bp)

# 6. 初回実行時にデータベースファイル(shop.db)を自動作成する
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    # debug=True にすると、ファイルを書き換えたら自動でアプリが再起動します
    print(app.url_map)
    app.run(debug=True)
    
