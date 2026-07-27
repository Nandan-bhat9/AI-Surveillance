"""
Page Blueprint for Server-Side Rendered Templates (if applicable)
"""

from flask import Blueprint, render_template

pages = Blueprint("pages", __name__)


@pages.route("/")
def home():
    return render_template("index.html")