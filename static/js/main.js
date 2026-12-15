// Chemica Inc. — site scripts (no dependencies)
(function () {
  'use strict';

  // Sticky header shadow
  var header = document.getElementById('site-header');
  function onScroll() {
    if (header) header.classList.toggle('scrolled', window.scrollY > 8);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile navigation toggle
  var toggle = document.getElementById('mobile-menu');
  var menu = document.getElementById('nav-menu');
  if (toggle && menu) {
    function setMenu(open) {
      menu.classList.toggle('active', open);
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    toggle.addEventListener('click', function () {
      setMenu(!menu.classList.contains('active'));
    });
    // Close the menu after picking a link (mobile)
    menu.addEventListener('click', function (e) {
      if (e.target && e.target.tagName === 'A') setMenu(false);
    });
    // Close on Escape, return focus to the toggle
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('active')) {
        setMenu(false);
        toggle.focus();
      }
    });
  }

  // Contact form status banner.
  // contact.php (or the hosted form service) redirects back to
  // /contact/?status=success or /contact/?status=error.
  var status = document.getElementById('form-status');
  if (status) {
    var params = new URLSearchParams(window.location.search);
    var state = params.get('status');
    var email = status.getAttribute('data-email') || '';
    if (state === 'success') {
      status.textContent =
        "Thank you! Your message has been sent. We'll get back to you shortly.";
      status.classList.add('success');
      status.hidden = false;
    } else if (state === 'error') {
      status.textContent =
        'Sorry, something went wrong and your message was not sent. ' +
        'Please try again, or email us directly' +
        (email ? ' at ' + email : '') +
        '.';
      status.classList.add('error');
      status.hidden = false;
    }
  }
})();