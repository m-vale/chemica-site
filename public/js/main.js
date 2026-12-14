// Chemica Inc. — site scripts (no dependencies)
(function () {
  'use strict';

  // Mobile navigation toggle
  var toggle = document.getElementById('mobile-menu');
  var menu = document.querySelector('.nav-menu');
  if (toggle && menu) {
    toggle.addEventListener('click', function () {
      menu.classList.toggle('active');
      toggle.setAttribute(
        'aria-expanded',
        menu.classList.contains('active') ? 'true' : 'false'
      );
    });
    // Close the menu after picking a link (mobile)
    menu.addEventListener('click', function (e) {
      if (e.target && e.target.tagName === 'A') {
        menu.classList.remove('active');
        toggle.setAttribute('aria-expanded', 'false');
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