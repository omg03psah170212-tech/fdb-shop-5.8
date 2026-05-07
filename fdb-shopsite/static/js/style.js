/**
 * INFOページの赤ボタン表示制御
 * 1-3件目を表示し、ボタン押下で4件目のみ表示に切り替える
 */

document.addEventListener("DOMContentLoaded", function () {
    const cards = document.querySelectorAll('.info-card');
    const btn = document.getElementById('load-more-btn');

    if (!cards.length || !btn) return;

    function showDefault() {
        cards.forEach((card, index) => {
            if (index < 3) {
                card.style.display = 'block';
                card.classList.remove('is-hidden');
            } else {
                card.style.display = 'none';
            }
        });
        btn.textContent = 'もっと見る';
    }

    function showFourthOnly() {
        cards.forEach((card, index) => {
            if (index === 3) {
                card.style.display = 'block';
                card.classList.remove('is-hidden');
            } else {
                card.style.display = 'none';
            }
        });
        btn.textContent = 'お知らせ一覧に戻る';
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    showDefault();

    btn.addEventListener('click', function () {
        if (btn.textContent === 'もっと見る') {
            showFourthOnly();
        } else {
            showDefault();
        }
    });
});



/* 画像がフワッと出てくる */

document.addEventListener("DOMContentLoaded", function () {
    const fadeElements = document.querySelectorAll('.scroll-fade-up-right, .scroll-fade-up-left,.scroll-fade-in-bottom');

    const observerOptions = {
        root: null,
        rootMargin: "0px",
        threshold: 0.1 // 要素が少しでも見えたら発火
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                // 要素が画面に入ったときにクラスを追加
                entry.target.classList.add('is-active');
            } else {
                entry.target.classList.remove('is-active');
            }
        });
    }, observerOptions);

    fadeElements.forEach(el => {
        observer.observe(el);
    });
});

/* =========================================
   画像をクリック、または放置で切り替える
   ========================================= */
$(document).ready(function () {
    const $img = $('#concept-image');

    if ($img.length === 0) return;

    // 2つの画像パスを配列として定義
    const images = [
        $img.attr('src'), // 最初の画像
        $img.attr('data-alt-src') // 2枚目の画像
    ];
    let currentIndex = 0;

    function changeImage() {
        console.log("画像切り替え実行中...");

        $img.addClass('fade-out');

        setTimeout(function () {
            // インデックスを切り替えて次の画像パスを取得（ループ）
            currentIndex = (currentIndex + 1) % images.length;
            $img.attr('src', images[currentIndex]);

            // 画像読み込み完了後にフェードイン
            $img.off('load').on('load', function () {
                $img.removeClass('fade-out');
            });
        }, 500);
    }

    // クリックで画像切り替え
    $img.on('click', function () {
        changeImage();
    });

    // 4秒ごとに永遠に切り替えを繰り返す
    setInterval(changeImage, 4000);
});


/* 文字下の線が動くアニメーション */
document.addEventListener("DOMContentLoaded", function () {
    // 1. スクロールアニメーションの要素（既存分）
    const fadeElements = document.querySelectorAll('.scroll-fade-up-right, .scroll-fade-up-left');

    // 2. 下線アニメーションの要素を追加
    const lineElements = document.querySelectorAll('.product-name');

    const observerOptions = {
        root: null,
        rootMargin: "0px",
        threshold: 0.2 // 要素が20%見えたら発火
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                // 画面に入ったときにクラスを追加
                entry.target.classList.add('is-active'); // アニメーション用

                // .product-name 用のクラス付与
                if (entry.target.classList.contains('product-name')) {
                    entry.target.classList.add('is-line-active');
                }
            } else {
                // スクロールで画面外に出たらクラスを削除（繰り返したい場合）
                entry.target.classList.remove('is-active');

                if (entry.target.classList.contains('product-name')) {
                    entry.target.classList.remove('is-line-active');
                }
            }
        });
    }, observerOptions);

    // 両方の要素を監視対象に登録
    fadeElements.forEach(el => observer.observe(el));
    lineElements.forEach(el => observer.observe(el));
});


/* レスポンシブ用の追加 */
const gnav = document.querySelector('.gnav');

gnav.addEventListener('wheel', (e) => {
    // 横スクロール可能な時だけ動作させる
    if (Math.abs(e.deltaY) < Math.abs(e.deltaX)) return;

    e.preventDefault();
    gnav.scrollLeft += e.deltaY;
});