
"""
from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()
"""

# render用の書き換え
import os
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

# 環境変数を読み込む。設定がない場合はローカルのSQLiteを使う（バックアップ用）
# Render上では「postgresql://...」というURLがここに入ります
database_url = os.environ.get('DATABASE_URL', 'sqlite:///local.db')

# SQLAlchemy 2.0系で postgres:// を要求された場合の修正（よくあるエラー対策）
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

db = SQLAlchemy(model_class=Base)

# Flaskアプリとの紐付け時にこのURLを使う設定にする
def init_db(app):
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
