<?php
/**
 * Chemica Inc. — contact form handler.
 *
 * Receives the POST from the Hugo contact form
 * (layouts/partials/contact-form.html), validates it, and delivers the
 * message with PHP mail(). Hugo copies this file to the web root as
 * /contact.php on build — deploy public/ as-is on any shared hosting with
 * PHP enabled (e.g. the LiteSpeed/cPanel hosting chemica-inc.com uses).
 *
 * Keep RECIPIENT in sync with params.email in config.toml.
 */

const RECIPIENT   = 'chemicainc@sbcglobal.net';
const REDIRECT_BASE = '/contact/';

// Minimal mb_substr fallback for hosts without mbstring.
if (!function_exists('mb_substr')) {
    function mb_substr($str, $start, $length = null) {
        return $length === null ? substr($str, $start) : substr($str, $start, $length);
    }
}

/** Read a POST field: strip CR/LF/control chars (header injection), trim, cap length. */
function field($key, $max) {
    $value = isset($_POST[$key]) ? (string)$_POST[$key] : '';
    $value = str_replace(array("\r", "\n", "\0"), '', $value);
    $value = preg_replace('/[\x00-\x1F\x7F]/', '', $value);
    return mb_substr(trim($value), 0, $max);
}

function go($status) {
    header('Location: ' . REDIRECT_BASE . '?status=' . $status, true, 302);
    exit;
}

// Only accept POSTs; anything else just lands back on the contact page.
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    go('error');
}

// Honeypot: bots fill the hidden "website" field. Pretend success so they
// don't learn they were caught.
if (field('website', 50) !== '') {
    go('success');
}

$name    = field('name', 100);
$email   = field('email', 150);
$phone   = field('phone', 50);
$company = field('company', 150);
$message = field('message', 5000);

$errors = array();
if ($name === '') {
    $errors[] = 'Name is required.';
}
if ($email === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    $errors[] = 'A valid email address is required.';
}
if ($message === '') {
    $errors[] = 'Message is required.';
}
if ($errors) {
    go('error');
}

$host    = isset($_SERVER['SERVER_NAME']) ? $_SERVER['SERVER_NAME'] : 'localhost';
$subject = 'Website inquiry from ' . $name;

$body  = "You have received a new message from the website contact form:\n\n";
$body .= "Name:    " . $name . "\n";
$body .= "Email:   " . $email . "\n";
if ($phone !== '')   { $body .= "Phone:   " . $phone . "\n"; }
if ($company !== '') { $body .= "Company: " . $company . "\n"; }
$body .= "\nMessage:\n" . $message . "\n";
$body .= "\n---\nSent from " . $host . " on " . date('Y-m-d H:i:s')
       . " (IP: " . ($_SERVER['REMOTE_ADDR'] ?? '') . ")\n";

$headers = array(
    'From'         => 'Chemica Website <noreply@' . $host . '>',
    'Reply-To'     => $name . ' <' . $email . '>',
    'Content-Type' => 'text/plain; charset=UTF-8',
    'X-Mailer'     => 'PHP/contact-form',
);

$ok = mail(RECIPIENT, $subject, $body, implode("\r\n", $headers));

go($ok ? 'success' : 'error');