from flask import Flask, render_template, request, redirect, url_for, flash, session, abort
from models import db, Contact
from config import Config
import secrets

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    @app.cli.command("db-init")
    def db_init():
        with app.app_context():
            db.create_all()
            print("Base de datos inicializada.")

    @app.cli.command("create-demo")
    def create_demo():
        with app.app_context():
            if not Contact.query.first():
                db.session.add_all([
                    Contact(name="Ada Lovelace", email="ada@example.com", phone="+44 20 0000 0000"),
                    Contact(name="Alan Turing", email="alan@example.com", phone="+44 20 1111 1111"),
                ])
                db.session.commit()
                print("Datos de ejemplo insertados.")
            else:
                print("La tabla ya tiene datos.")

    def csrf_token():
        if "csrf" not in session:
            session["csrf"] = secrets.token_hex(16)
        return session["csrf"]

    def csrf_check(token: str) -> bool:
        return token and session.get("csrf") and secrets.compare_digest(session["csrf"], token)

    @app.context_processor
    def inject_csrf():
        return {"csrf_token": csrf_token()}

    @app.route("/", methods=["GET"])
    def index():
        q = request.args.get("q", "").strip()
        if q:
            rows = Contact.query.filter(
                (Contact.name.ilike(f"%{q}%")) | (Contact.email.ilike(f"%{q}%"))
            ).order_by(Contact.id.desc()).all()
        else:
            rows = Contact.query.order_by(Contact.id.desc()).all()
        return render_template("index.html", rows=rows, q=q)

    @app.route("/create", methods=["GET", "POST"])
    def create():
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            phone = request.form.get("phone", "").strip()
            if not name or not email:
                flash("Nombre y email son obligatorios.", "danger")
                return render_template("create.html", name=name, email=email, phone=phone)
            try:
                c = Contact(name=name, email=email, phone=phone or None)
                db.session.add(c)
                db.session.commit()
                flash("Contacto creado.", "success")
                return redirect(url_for("index"))
            except Exception as ex:
                db.session.rollback()
                flash(f"Error: {ex}", "danger")
        return render_template("create.html")

    @app.route("/edit/<int:cid>", methods=["GET", "POST"])
    def edit(cid: int):
        c = Contact.query.get_or_404(cid)
        if request.method == "POST":
            c.name = request.form.get("name", "").strip()
            c.email = request.form.get("email", "").strip()
            c.phone = request.form.get("phone", "").strip() or None
            if not c.name or not c.email:
                flash("Nombre y email son obligatorios.", "danger")
                return render_template("edit.html", c=c)
            try:
                db.session.commit()
                flash("Contacto actualizado.", "success")
                return redirect(url_for("index"))
            except Exception as ex:
                db.session.rollback()
                flash(f"Error: {ex}", "danger")
        return render_template("edit.html", c=c)

    @app.route("/delete/<int:cid>", methods=["POST"])
    def delete(cid: int):
        token = request.form.get("csrf")
        if not csrf_check(token):
            abort(403, description="CSRF inválido")
        c = Contact.query.get_or_404(cid)
        try:
            db.session.delete(c)
            db.session.commit()
            flash("Contacto eliminado.", "info")
        except Exception as ex:
            db.session.rollback()
            flash(f"Error: {ex}", "danger")
        return redirect(url_for("index"))

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
