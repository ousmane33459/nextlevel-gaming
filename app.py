from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from database import get_db, init_db
from config import Config

app = Flask(__name__)
app.secret_key = Config.SECRET_KEY


# ─── PAGE PRINCIPALE ───────────────────────────────────────────
@app.route('/')
def index():
    db = get_db()
    tournois = db.execute('SELECT * FROM tournois ORDER BY id').fetchall()
    nb_joueurs = db.execute('SELECT COUNT(*) FROM joueurs').fetchone()[0]
    nb_tournois = db.execute('SELECT COUNT(*) FROM tournois').fetchone()[0]

    inscrits = {}
    for t in tournois:
        n = db.execute(
            'SELECT COUNT(*) FROM inscriptions WHERE tournoi_id = ?', (t['id'],)
        ).fetchone()[0]
        inscrits[t['id']] = n

    db.close()
    return render_template('index.html',
                           tournois=tournois,
                           inscrits=inscrits,
                           nb_joueurs=nb_joueurs,
                           nb_tournois=nb_tournois)


# ─── INSCRIPTION + INFOS PAIEMENT ─────────────────────────────
@app.route('/inscrire', methods=['POST'])
def inscrire():
    prenom     = request.form.get('prenom', '').strip()
    nom        = request.form.get('nom', '').strip()
    telephone  = request.form.get('telephone', '').strip()
    tournoi_id = request.form.get('tournoi_id', '').strip()

    if not all([prenom, nom, telephone, tournoi_id]):
        return jsonify({'success': False, 'message': 'Tous les champs sont requis'}), 400

    db = get_db()
    try:
        db.execute(
            'INSERT OR IGNORE INTO joueurs (prenom, nom, telephone) VALUES (?, ?, ?)',
            (prenom, nom, telephone)
        )
        joueur = db.execute(
            'SELECT id FROM joueurs WHERE telephone = ?', (telephone,)
        ).fetchone()

        deja = db.execute(
            'SELECT id FROM inscriptions WHERE joueur_id = ? AND tournoi_id = ?',
            (joueur['id'], tournoi_id)
        ).fetchone()

        if deja:
            return jsonify({'success': False, 'message': 'Tu es déjà inscrit à ce tournoi'}), 400

        tournoi = db.execute(
            'SELECT * FROM tournois WHERE id = ?', (tournoi_id,)
        ).fetchone()

        nb_inscrits = db.execute(
            'SELECT COUNT(*) FROM inscriptions WHERE tournoi_id = ?', (tournoi_id,)
        ).fetchone()[0]

        if nb_inscrits >= tournoi['max_joueurs']:
            return jsonify({'success': False, 'message': 'Ce tournoi est complet'}), 400

        db.execute(
            'INSERT INTO inscriptions (joueur_id, tournoi_id) VALUES (?, ?)',
            (joueur['id'], tournoi_id)
        )
        db.commit()

        # Message WhatsApp pré-rempli
        wa_message = (
            f"Bonjour NLG ! 🎮\n"
            f"Je viens de payer pour le tournoi.\n"
            f"👤 Nom : {prenom} {nom}\n"
            f"📱 Tel : {telephone}\n"
            f"🏆 Tournoi : {tournoi['nom']}\n"
            f"💰 Mise : {tournoi['mise']} XOF\n"
            f"Voici ma capture d'écran de paiement ✅"
        )

        return jsonify({
            'success': True,
            'prenom': prenom,
            'nom': nom,
            'telephone': telephone,
            'tournoi': tournoi['nom'],
            'mise': tournoi['mise'],
            'wave_number': Config.WAVE_NUMBER,
            'om_number': Config.OM_NUMBER,
            'whatsapp_number': Config.WHATSAPP_NUMBER,
            'wa_message': wa_message
        })

    except Exception as e:
        db.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        db.close()


# ─── CONFIRMER PAIEMENT (ADMIN) ────────────────────────────────
@app.route('/admin/confirmer/<int:inscription_id>', methods=['POST'])
def confirmer_paiement(inscription_id):
    if not session.get('admin'):
        return jsonify({'success': False}), 403
    db = get_db()
    db.execute(
        "UPDATE inscriptions SET statut_paiement = 'confirme' WHERE id = ?",
        (inscription_id,)
    )
    db.commit()
    db.close()
    return jsonify({'success': True})


# ─── ADMIN LOGIN ───────────────────────────────────────────────
@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == Config.ADMIN_USERNAME and password == Config.ADMIN_PASSWORD:
            session['admin'] = True
            return redirect(url_for('admin_dashboard'))
        return render_template('admin/login.html', error='Identifiants incorrects')
    return render_template('admin/login.html')


@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    db = get_db()
    tournois = db.execute('SELECT * FROM tournois ORDER BY id').fetchall()
    joueurs  = db.execute('SELECT * FROM joueurs ORDER BY date_inscription DESC').fetchall()
    inscriptions = db.execute('''
        SELECT i.id, j.prenom, j.nom, j.telephone,
               t.nom AS tournoi, i.statut_paiement, i.date_inscription
        FROM inscriptions i
        JOIN joueurs j ON i.joueur_id = j.id
        JOIN tournois t ON i.tournoi_id = t.id
        ORDER BY i.date_inscription DESC
    ''').fetchall()
    db.close()
    return render_template('admin/dashboard.html',
                           tournois=tournois,
                           joueurs=joueurs,
                           inscriptions=inscriptions)


@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('admin_login'))


# ─── LANCEMENT ─────────────────────────────────────────────────
if __name__ == '__main__':
    init_db()
    app.run(debug=True)