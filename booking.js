// booking.js
document.addEventListener("DOMContentLoaded", function () {
    const bookBtns = document.querySelectorAll('.bookNowBtn');
    bookBtns.forEach(btn => {
        btn.addEventListener('click', function () {
            const hotelName = encodeURIComponent(btn.getAttribute('data-hotel'));
            window.location.href = `booking.html?hotel=${hotelName}`;
        });
    });
});
