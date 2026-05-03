// ===== HAMBURGER =====
const hamburger = document.getElementById('hamburger');
const navLinks  = document.getElementById('navLinks');
hamburger.addEventListener('click', () => navLinks.classList.toggle('open'));

// ===== COMPTEURS =====
function animateCounters() {
  document.querySelectorAll('[data-target]').forEach(el => {
    const target = parseInt(el.dataset.target);
    const suffix = el.dataset.suffix || '';
    let current  = 0;
    const step   = Math.ceil(target / 60);
    const timer  = setInterval(() => {
      current = Math.min(current + step, target);
      el.textContent = current + suffix;
      if (current >= target) clearInterval(timer);
    }, 25);
  });
}

// ===== SCROLL ANIMATIONS =====
const observer = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      if (e.target.id === 'hero') animateCounters();
      e.target.querySelectorAll('.fade-up').forEach(el => {
        el.style.opacity = '1';
      });
    }
  });
}, { threshold: 0.15 });

document.querySelectorAll('section').forEach(s => observer.observe(s));

// ===== SMOOTH SCROLL =====
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', e => {
    const target = document.querySelector(link.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth' });
      navLinks.classList.remove('open');
    }
  });
});

// ===== TOAST =====
function showToast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 3500);
}

// ===== DONNÉES PAIEMENT (stockées après inscription) =====
let dataPaiement = {};

// ===== OUVRIR INSCRIPTION DEPUIS UNE CARD =====
function ouvrirInscription(id, nom, mise) {
  const select = document.getElementById('tournoi_id');
  if (select) select.value = id;
  document.getElementById('inscription').scrollIntoView({ behavior: 'smooth' });
  showToast(`🎮 ${nom} sélectionné`);
}

// ===== SOUMETTRE L'INSCRIPTION → OUVRIR MODAL =====
async function handleInscription() {
  const prenom    = document.getElementById('prenom').value.trim();
  const nom       = document.getElementById('nom').value.trim();
  const telephone = document.getElementById('telephone').value.trim();
  const tournoi   = document.getElementById('tournoi_id').value;

  if (!prenom || !nom || !telephone || !tournoi) {
    showToast('⚠ REMPLIS TOUS LES CHAMPS');
    return;
  }

  const formData = new FormData();
  formData.append('prenom', prenom);
  formData.append('nom', nom);
  formData.append('telephone', telephone);
  formData.append('tournoi_id', tournoi);

  try {
    const res  = await fetch('/inscrire', { method: 'POST', body: formData });
    const data = await res.json();

    if (data.success) {
      // Stocker les infos pour le modal
      dataPaiement = data;

      // Remplir le récap du modal
      document.getElementById('modalRecap').innerHTML = `
        👤 ${data.prenom} ${data.nom} &nbsp;|&nbsp;
        🏆 ${data.tournoi} &nbsp;|&nbsp;
        💰 MISE : ${data.mise.toLocaleString()} XOF
      `;

      // Remplir les numéros
      document.getElementById('waveNum').textContent  = data.wave_number;
      document.getElementById('omNum').textContent    = data.om_number;

      // Réinitialiser le modal
      document.querySelectorAll('.pay-option').forEach(b => b.classList.remove('selected'));
      document.getElementById('btnWaConfirm').style.display = 'none';

      // Ouvrir le modal
      document.getElementById('modalPaiement').classList.add('open');

    } else {
      showToast('⚠ ' + data.message.toUpperCase());
    }
  } catch (err) {
    showToast('⚠ ERREUR RÉSEAU');
  }
}

// ===== FERMER MODAL =====
function fermerModal() {
  document.getElementById('modalPaiement').classList.remove('open');
}

// Fermer en cliquant en dehors
document.getElementById('modalPaiement').addEventListener('click', function(e) {
  if (e.target === this) fermerModal();
});

// ===== PAYER WAVE =====
function payerWave() {
  document.querySelectorAll('.pay-option').forEach(b => b.classList.remove('selected'));
  document.getElementById('btnWave').classList.add('selected');
  document.getElementById('btnWaConfirm').style.display = 'flex';

  // Ouvre l'app Wave si sur mobile, sinon affiche le numéro
  const waveUrl = `https://wave.com/send?phone=${dataPaiement.wave_number}&amount=${dataPaiement.mise}`;
  window.open(waveUrl, '_blank');

  showToast('📱 WAVE — Envoie ' + dataPaiement.mise.toLocaleString() + ' XOF au ' + dataPaiement.wave_number);
}

// ===== PAYER ORANGE MONEY =====
function payerOrangeMoney() {
  document.querySelectorAll('.pay-option').forEach(b => b.classList.remove('selected'));
  document.getElementById('btnOM').classList.add('selected');
  document.getElementById('btnWaConfirm').style.display = 'flex';

  showToast('🟠 ORANGE MONEY — Envoie ' + dataPaiement.mise.toLocaleString() + ' XOF au ' + dataPaiement.om_number);
}

// ===== CONFIRMER VIA WHATSAPP =====
function confirmerWhatsapp() {
  const msg = encodeURIComponent(dataPaiement.wa_message);
  window.open(`https://wa.me/${dataPaiement.whatsapp_number}?text=${msg}`, '_blank');
  fermerModal();
  showToast('✔ INSCRIPTION CONFIRMÉE — EN ATTENTE DE VALIDATION ADMIN');
}

// ===== GOOGLE (V3) =====
function handleGoogle() {
  showToast('// GOOGLE AUTH — BIENTÔT DISPONIBLE');
}

setTimeout(animateCounters, 500);