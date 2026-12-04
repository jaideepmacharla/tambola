#!/usr/bin/env python3
"""
Tambola Live Pro - Build Script
Compiles make_app.py (CSS & HTML) and app_js.py (JavaScript) into index.html
"""
import os
import sys

def build():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, base_dir)
    import make_app
    import app_js

    dest = os.path.join(base_dir, "index.html")

    css = make_app.get_css()
    body = make_app.get_html_body()

    js_parts = [
        app_js.get_javascript(),
        app_js.get_javascript_part2(),
        app_js.get_javascript_part3(),
        app_js.get_javascript_part4(),
        app_js.get_javascript_part5()
    ]
    full_js = "\n".join(js_parts)

    full_html = f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <title>Tambola Live Pro - Multiplayer Housie</title>
  <style>
{css}
  </style>
</head>
<body>
{body}
  <script>
{full_js}
  </script>
</body>
</html>
'''
    with open(dest, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"[Build] Successfully generated {dest} ({len(full_html)} bytes)")

if __name__ == "__main__":
    build()
