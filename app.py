from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tickets.db'
db = SQLAlchemy(app)

class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Open')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@app.route('/')
def index():
    tickets = Ticket.query.order_by(Ticket.created_at.desc()).all()
    return render_template('index.html', tickets=tickets)

# --- ADD THIS SECTION TO FIX THE ERROR ---

@app.route('/create', methods=['GET', 'POST'])
def create_ticket():
    if request.method == 'POST':
        ticket_title = request.form['title']
        ticket_description = request.form['description']
        new_ticket = Ticket(title=ticket_title, description=ticket_description)
        db.session.add(new_ticket)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('new_ticket.html')

@app.route('/ticket/<int:ticket_id>')
def view_ticket(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    return render_template('ticket_details.html', ticket=ticket)

@app.route('/close/<int:ticket_id>', methods=['POST'])
def close_ticket(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    ticket.status = 'Closed'
    db.session.commit()
    return redirect(url_for('view_ticket', ticket_id=ticket.id))
def delete_ticket(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    db.session.delete(ticket)
    db.session.commit()
    return redirect(url_for('index'))
# ------------------------------------------

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
