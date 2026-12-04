"""Private Unix-socket PDF renderer; one bounded child process per upload."""
import json, multiprocessing, os, resource, socketserver
from http.server import BaseHTTPRequestHandler
from parser import parse


def worker(data, pipe):
    resource.setrlimit(resource.RLIMIT_AS, (512 * 1024**2, 512 * 1024**2))
    resource.setrlimit(resource.RLIMIT_CPU, (25, 30))
    try:
        payload = json.dumps(parse(data), ensure_ascii=False).encode()
        if len(payload) > 40 * 1024**2: raise ValueError('Hasil PDF terlalu besar. Bagi berkas menjadi beberapa bagian.')
        pipe.send_bytes(payload)
    except Exception as exc:
        message = str(exc) if isinstance(exc, ValueError) else 'PDF rusak atau tidak dapat dibaca.'
        pipe.send_bytes(json.dumps({'error': message}).encode())
    finally:
        pipe.close()


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.connection.settimeout(45)
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if self.path != '/parse' or not 0 < size <= 3145728:
                self.send_error(400); return
            data = self.rfile.read(size)
            if len(data) != size or not data.startswith(b'%PDF-'):
                self.send_error(400); return
            receiver, sender = multiprocessing.Pipe(False)
            process = multiprocessing.Process(target=worker, args=(data, sender))
            process.start(); sender.close()
            try:
                if not receiver.poll(35): raise ValueError('PDF terlalu rumit. Bagi menjadi berkas yang lebih kecil.')
                payload = receiver.recv_bytes(40 * 1024**2)
            finally:
                receiver.close()
                process.join(1)
                if process.is_alive(): process.terminate(); process.join(2)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(payload)))
            self.end_headers(); self.wfile.write(payload)
        except (ValueError, EOFError, OSError):
            self.send_error(422, 'PDF tidak dapat diproses; periksa berkas atau bagi halaman.')

    def log_message(self, fmt, *args):
        pass  # Do not log uploaded question content.


if __name__ == '__main__':
    path = os.environ.get('QUESTION_PDF_SOCKET', '/tmp/projectpintar-pdf/worker.sock')
    if os.path.exists(path): os.unlink(path)
    with socketserver.UnixStreamServer(path, Handler) as server:
        os.chmod(path, 0o660)
        server.serve_forever()
