from flask import Flask, render_template, redirect, url_for, flash, request
from sqlalchemy.exc import IntegrityError
from dotenv import load_dotenv

from config import Config
from models import db, Contact
from forms import ContactForm, DeleteForm

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    # Create tables
    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        contacts = Contact.query.order_by(Contact.name.asc()).all()
        return render_template("contacts_list.html", contacts=contacts)

    @app.route("/add", methods=["GET", "POST"])
    def add_contact():
        form = ContactForm()
        if form.validate_on_submit():
            c = Contact(
                name=form.name.data.strip(),
                phone=form.phone.data.strip(),
                email=form.email.data.strip().lower(),
                address=form.address.data.strip() if form.address.data else None
            )
            try:
                db.session.add(c)
                db.session.commit()
                flash("Contact added successfully.", "success")
                return redirect(url_for("index"))
            except IntegrityError:
                db.session.rollback()
                flash("Phone or email already exists. Use unique values.", "danger")
        return render_template("contact_form.html", form=form, form_title="Add Contact")

    @app.route("/edit/<int:contact_id>", methods=["GET", "POST"])
    def edit_contact(contact_id):
        contact = Contact.query.get_or_404(contact_id)
        form = ContactForm(obj=contact)
        if form.validate_on_submit():
            contact.name = form.name.data.strip()
            contact.phone = form.phone.data.strip()
            contact.email = form.email.data.strip().lower()
            contact.address = form.address.data.strip() if form.address.data else None
            try:
                db.session.commit()
                flash("Contact updated successfully.", "success")
                return redirect(url_for("index"))
            except IntegrityError:
                db.session.rollback()
                flash("Phone or email already exists. Use unique values.", "danger")
                return redirect(url_for("edit_contact", contact_id=contact.id))
        return render_template("contact_form.html", form=form, form_title="Edit Contact", contact=contact)

    @app.route("/delete/<int:contact_id>", methods=["POST"])
    def delete_contact(contact_id):
        form = DeleteForm()
        if not form.validate_on_submit():
            flash("Invalid delete request.", "danger")
            return redirect(url_for("index"))

        contact = Contact.query.get_or_404(contact_id)
        db.session.delete(contact)
        db.session.commit()
        flash("Contact deleted.", "warning")
        return redirect(url_for("index"))

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
