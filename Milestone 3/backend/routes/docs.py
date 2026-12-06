"""A web page that shows the whole API and lets you try every call: open /api/docs in a browser.
It uses Swagger UI (loaded from a public CDN) to draw the page from our swagger.yaml file."""
import os

from flask import Blueprint, Response, send_file

bp = Blueprint("docs", __name__, url_prefix="/api")

SWAGGER_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "swagger.yaml")
SWAGGER_UI_VERSION = "5.17.14"

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mentor Connect API</title>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/swagger-ui/VERSION/swagger-ui.min.css">
</head>
<body>
  <div id="swagger"></div>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/swagger-ui/VERSION/swagger-ui-bundle.min.js"></script>
  <script>
    // Draws the page from our own swagger.yaml. "Authorize" takes the token that /api/auth/login gives you.
    SwaggerUIBundle({ url: "/api/swagger.yaml", dom_id: "#swagger", persistAuthorization: true });
  </script>
</body>
</html>""".replace("VERSION", SWAGGER_UI_VERSION)


@bp.get("/docs")
def docs_page():
    return Response(PAGE, mimetype="text/html")


@bp.get("/swagger.yaml")
def swagger_file():
    return send_file(SWAGGER_FILE, mimetype="application/yaml")
