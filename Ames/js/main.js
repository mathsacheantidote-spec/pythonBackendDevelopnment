(function ($) {
    "use strict";

    // Spinner
    var spinner = function () {
        setTimeout(function () {
            if ($('#spinner').length > 0) {
                $('#spinner').removeClass('show');
            }
        }, 1);
    };
    spinner();
    
    
    // Initiate the wowjs
    new WOW().init();


    // Navigation menu
    $('#menuToggle').click(function () {
        $('#menuPanel').toggleClass('open');
        $('body').toggleClass('menu-open');

        let isOpen = $('#menuPanel').hasClass('open');

        $(this).attr({
            'aria-expanded': isOpen,
            'aria-label': isOpen ? 'Close navigation menu' : 'Open navigation menu'
        }).html(isOpen
            ? '<i class="fa-solid fa-xmark"></i>'
            : '<i class="fa-solid fa-bars"></i>'
        );
    });

    $('.menu-links a').click(function () {
        $('#menuPanel').removeClass('open');
        $('body').removeClass('menu-open');
        $('#menuToggle').attr({
            'aria-expanded': 'false',
            'aria-label': 'Open navigation menu'
        }).html('<i class="fa-solid fa-bars"></i>');
    });

    $(document).keydown(function (e) {
        if (e.key === 'Escape') {
            $('.menu-links a').first().trigger('click');
        }
    });
        

    // Sticky header & back to top
    $(window).scroll(function () {
        if ($(this).scrollTop() > 40) {
            $('#topbar').addClass('scrolled');
        } else {
            $('#topbar').removeClass('scrolled');
        }

        if ($(this).scrollTop() > 600) {
            $('#backToTop').addClass('show');
        } else {
            $('#backToTop').removeClass('show');
        }
    });

    $('#backToTop').click(function () {
        $('html, body').animate({scrollTop: 0}, 1500, 'easeInOutExpo');
        return false;
    });


    // Countdown
    var weddingDate = new Date('2045-01-01T17:00:00');

    function updateCountdown() {
        var diff = weddingDate - new Date();

        if (diff <= 0) {
            $('#days, #hours, #minutes, #seconds').text('00');
            return;
        }

        var days = Math.floor(diff / 86400000);
        var hours = Math.floor(diff / 3600000) % 24;
        var minutes = Math.floor(diff / 60000) % 60;
        var seconds = Math.floor(diff / 1000) % 60;

        $('#days').text(String(days).padStart(2, '0'));
        $('#hours').text(String(hours).padStart(2, '0'));
        $('#minutes').text(String(minutes).padStart(2, '0'));
        $('#seconds').text(String(seconds).padStart(2, '0'));
    }

    updateCountdown();
    setInterval(updateCountdown, 1000);

})(jQuery);

