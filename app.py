
from flask import Flask, render_template, request, redirect, url_for, session, flash
from dotenv import load_dotenv
import psycopg
import os
from functools import wraps

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")



def get_db_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "university_db"),
        user=os.getenv("DB_USER", "university_user"),
        password=os.getenv("DB_PASSWORD", "umbb_dev_password")
    )





def login_required(route):
    @wraps(route)
    def wrapper(*args, **kwargs):
        if not session.get("admin_logged_in"):
            return redirect(url_for("admin_login"))
        return route(*args, **kwargs)
    return wrapper


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/departments")
def departments():
    return render_template("departments.html")


@app.route("/news")
def news():
    with get_db_connection() as conn:
        announcements = conn.execute(
            """
            SELECT id, title, content, category, published_date
            FROM announcements
            ORDER BY published_date DESC, id DESC
            """
        ).fetchall()

    return render_template("news.html", announcements=announcements)


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if (username == os.getenv("ADMIN_USERNAME")
                and password == os.getenv("ADMIN_PASSWORD")):
            session["admin_logged_in"] = True
            return redirect(url_for("admin_dashboard"))

        flash("Invalid username or password.")

    return render_template("admin_login.html")


@app.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("admin_login"))


@app.route("/admin")
@login_required
def admin_dashboard():
    with get_db_connection() as conn:
        announcements = conn.execute(
            """
            SELECT id, title, content, category, published_date
            FROM announcements
            ORDER BY id DESC
            """
        ).fetchall()

    return render_template(
        "admin_dashboard.html",
        announcements=announcements
    )


@app.route("/admin/add", methods=["GET", "POST"])
@login_required
def add_announcement():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        category = request.form.get("category", "").strip()

        if title and content:
            with get_db_connection() as conn:
                conn.execute(
                    """
                    INSERT INTO announcements (title, content, category)
                    VALUES (%s, %s, %s)
                    """,
                    (title, content, category)
                )
            flash("Announcement added successfully!")
            return redirect(url_for("admin_dashboard"))

        flash("Title and content are required.")

    return render_template("admin_add.html")


@app.route("/admin/edit/<int:announcement_id>", methods=["GET", "POST"])
@login_required
def edit_announcement(announcement_id):
    with get_db_connection() as conn:
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            content = request.form.get("content", "").strip()
            category = request.form.get("category", "").strip()

            if title and content:
                conn.execute(
                    """
                    UPDATE announcements
                    SET title = %s, content = %s, category = %s
                    WHERE id = %s
                    """,
                    (title, content, category, announcement_id)
                )
                flash("Announcement updated successfully!")
                return redirect(url_for("admin_dashboard"))

            flash("Title and content are required.")

        announcement = conn.execute(
            """
            SELECT id, title, content, category
            FROM announcements
            WHERE id = %s
            """,
            (announcement_id,)
        ).fetchone()

    if announcement is None:
        return "Announcement not found", 404

    return render_template("admin_edit.html", announcement=announcement)


@app.route("/admin/delete/<int:announcement_id>", methods=["POST"])
@login_required
def delete_announcement(announcement_id):
    with get_db_connection() as conn:
        conn.execute(
            "DELETE FROM announcements WHERE id = %s",
            (announcement_id,)
        )

    flash("Announcement deleted successfully!")
    return redirect(url_for("admin_dashboard"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

