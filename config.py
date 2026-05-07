"""
共通設定なので触らない
触るときは報告お願いします
"""
import os
from dotenv import load_dotenv
load_dotenv('.env')

# configのパスを取得
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # 1.データベースの設定
    """
    # 各自のPCの実行ファイルと同じ場所に「shop.db」を作るという指定
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'shop.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    """
    # render用書き換え
    # Renderの環境変数 DATABASE_URL があれば使い、なければ SQLite を使う
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///shop.db')
    
    # Renderで postgres:// となった場合の対策
    if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace("postgres://", "postgresql://", 1)

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # 2.セキュリティ設定
    # ログイン機能(セッション)用の合言葉
    SECRET_KEY = 'group-work-secret-key'
    
    # 3. 今回の特別ルール：共通パスワード
    # 登録機能を作らないため、ここに正解のパスワードを書いておく
    ADMIN_PASSWORD = 'password123'

    # 4. 画像の保存先指定（もし必要なら）
    # アップロードされた画像を保存するフォルダの場所
    BASE_DIR = os.path.dirname(os.path.abspath(__file__)) # ディレクトリの絶対パス
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'img') # 絶対パスと保存先フォルダのパスをつなげる

    # 5.メールアドレスの設定
    MAIL_SERVER = os.getenv('MAIL_SERVER')
    MAIL_PORT = int(os.getenv('MAIL_PORT', 2525))
    MAIL_USERNAME = os.getenv('MAIL_USERNAME')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD')
    MAIL_USE_TLS = os.getenv('MAIL_USE_TLS') == 'True'
    MAIL_DEFAULT_SENDER = os.getenv('MAIL_DEFAULT_SENDER')
    ADMIN_EMAIL = os.getenv('ADMIN_EMAIL')
    SECRET_KEY = 'your-secret-key'    
    # 実際の送信を止める
    MAIL_SUPPRESS_SEND = False