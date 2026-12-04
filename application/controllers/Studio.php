<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/** Isolated, read-only animation studio. No database or learning-state writes. */
class Studio extends CI_Controller
{
    public function _remap($method, $params = array())
    {
        if (!in_array($this->input->method(TRUE), array('GET', 'HEAD'), TRUE)) {
            $this->output->set_header('Allow: GET, HEAD')->set_status_header(405);
            return;
        }
        // Release the existing session lock before serving reusable media files.
        if (session_status() === PHP_SESSION_ACTIVE) {
            session_write_close();
        }
        $path = $method === 'index' && empty($params) ? 'index.html' : implode('/', array_merge(array($method), $params));
        $mime = NULL;
        if ($path === 'index.html') {
            $mime = 'text/html';
        } elseif ($path === 'style.css') {
            $mime = 'text/css';
        } elseif ($path === 'episodes/diskon.json') {
            $mime = 'application/json';
        } elseif ($path === 'assets/environment/sky-1k.hdr') {
            $mime = 'application/octet-stream';
        } elseif (preg_match('~\Aassets/(?:chunks/)?[a-zA-Z0-9_-]+\.js\z~D', $path)) {
            $mime = 'application/javascript';
        } elseif (preg_match('~\Aassets/portraits/(?:pijar|cipta|tegar|rukun|waskita|bima|nara)-v2\.png\z~D', $path)) {
            $mime = 'image/png';
        } elseif (preg_match('~\Aassets/audio/[a-zA-Z0-9_-]+\.wav\z~D', $path)) {
            $mime = 'audio/wav';
        } elseif (preg_match('~\Aassets/[a-zA-Z0-9_-]+\.wasm\z~D', $path)) {
            $mime = 'application/wasm';
        } elseif (preg_match('~\Aassets/[a-zA-Z0-9_-]+-LICENSE\.txt\z~D', $path)) {
            $mime = 'text/plain';
        } elseif ($path === 'assets/video/project-pintar-diskon-portrait.mp4') {
            $mime = 'video/mp4';
        }
        $file = FCPATH . 'studio-animasi/' . $path;
        if ($mime === NULL || !is_file($file)) {
            show_404();
            return;
        }
        $this->output->set_content_type($mime)
            ->set_header('X-Content-Type-Options: nosniff')
            ->set_header('X-Robots-Tag: noindex, nofollow')
            ->set_header('Cache-Control: no-cache');
        if ($mime === 'video/mp4') {
            $size = filesize($file);
            $start = 0;
            $end = $size - 1;
            $range = $this->input->server('HTTP_RANGE');
            $this->output->set_header('Accept-Ranges: bytes');
            if ($range && $this->input->method(TRUE) === 'GET') {
                if (!preg_match('~\Abytes=(\d*)-(\d*)\z~D', $range, $parts) || ($parts[1] === '' && $parts[2] === '')) {
                    $this->output->set_status_header(416)->set_header('Content-Range: bytes */' . $size);
                    return;
                }
                if ($parts[1] === '') {
                    $start = max(0, $size - (int) $parts[2]);
                } else {
                    $start = (int) $parts[1];
                    if ($parts[2] !== '') {
                        $end = min($end, (int) $parts[2]);
                    }
                }
                if ($start > $end || $start >= $size) {
                    $this->output->set_status_header(416)->set_header('Content-Range: bytes */' . $size);
                    return;
                }
                $this->output->set_status_header(206)->set_header('Content-Range: bytes ' . $start . '-' . $end . '/' . $size);
            }
            $length = $end - $start + 1;
            $this->output->set_header('Content-Length: ' . $length);
            if ($this->input->method(TRUE) !== 'HEAD') {
                $this->output->set_output(file_get_contents($file, FALSE, NULL, $start, $length));
            }
            return;
        }
        if ($this->input->method(TRUE) === 'HEAD') {
            return;
        }
        $content = file_get_contents($file);
        if ($path === 'index.html') {
            $base = htmlspecialchars(rtrim(site_url('studio'), '/') . '/', ENT_QUOTES, 'UTF-8');
            $content = str_replace('<!--STUDIO_BASE-->', '<base href="' . $base . '">', $content);
        }
        $this->output->set_output($content);
    }
}
