"""Link the Arabic font stylesheet into the Frappe HR single-page apps.

The Inter font bundled with these apps holds a few Arabic letters in their
isolated form only, so words break apart. The pages offer no hook for extra
CSS, so the link is added to the finished HTML.
https://github.com/frappe/frappe-ui/issues/1385
"""

from kader_arabic import __version__

APP_PATHS = ("/hrms", "/hr")
LINK = f'<link rel="stylesheet" href="/assets/kader_arabic/css/arabic.css?v={__version__}">'


def add_arabic_font(response=None, request=None):
	if response is None or request is None or request.method != "GET":
		return
	path = request.path.rstrip("/")
	if not any(path == p or path.startswith(p + "/") for p in APP_PATHS):
		return
	if response.status_code != 200 or response.mimetype != "text/html" or response.is_streamed:
		return
	html = response.get_data(as_text=True)
	if LINK in html or "</head>" not in html:
		return
	response.set_data(html.replace("</head>", LINK + "</head>", 1))
