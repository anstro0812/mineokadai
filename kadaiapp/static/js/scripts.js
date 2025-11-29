/*!
* Start Bootstrap - Simple Sidebar v6.0.6 (https://startbootstrap.com/template/simple-sidebar)
* Copyright 2013-2023 Start Bootstrap
* Licensed under MIT (https://github.com/StartBootstrap/startbootstrap-simple-sidebar/blob/master/LICENSE)
*/
// 
// Scripts
// 

window.addEventListener('DOMContentLoaded', () => {

    const sidebarToggle = document.body.querySelector('#sidebarToggle');

    if (sidebarToggle) {

        // ページロード中は初回復元クラスを追加
        document.body.classList.add('sb-initial-load');

        // ページロード時のサイドバー状態復元
        if (localStorage.getItem('sb|sidebar-toggle') === 'true') {
            document.body.classList.add('sb-sidenav-toggled');
        } else {
            document.body.classList.remove('sb-sidenav-toggled');
        }

        // ブラウザにレンダリングさせた後に transition を有効化
        setTimeout(() => {
            document.body.classList.remove('sb-initial-load');
        }, 0);

        // クリックイベントで開閉
        sidebarToggle.addEventListener('click', (event) => {
            event.preventDefault();
            document.body.classList.toggle('sb-sidenav-toggled');
            localStorage.setItem('sb|sidebar-toggle', document.body.classList.contains('sb-sidenav-toggled'));
        });
    }

});
