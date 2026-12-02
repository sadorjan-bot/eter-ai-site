// Formulaire de contact eter.ai -> Brevo
// Variables d'environnement à saisir dans Vercel (jamais dans le code) :
//   BREVO_API_KEY   clé API Brevo
//   BREVO_LIST_ID   numéro de la liste Brevo des contacts du site
//   CONTACT_TO      adresse qui reçoit les messages
//   SENDER_EMAIL    expéditeur validé dans Brevo
const API = "https://api.brevo.com/v3";

function lireCorps(req) {
  if (req.body && typeof req.body === "object") return Promise.resolve(req.body);
  return new Promise((ok, ko) => {
    let s = "";
    req.on("data", (c) => { s += c; if (s.length > 20000) ko(new Error("trop long")); });
    req.on("end", () => ok(Object.fromEntries(new URLSearchParams(s))));
    req.on("error", ko);
  });
}

const echap = (t) => String(t || "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const court = (t, n) => String(t || "").trim().slice(0, n);

async function brevo(chemin, corps) {
  const r = await fetch(API + chemin, {
    method: "POST",
    headers: { "api-key": process.env.BREVO_API_KEY, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify(corps),
  });
  if (!r.ok && r.status !== 204) throw new Error(`Brevo ${chemin} ${r.status} ${await r.text()}`);
}

module.exports = async (req, res) => {
  const retour = (page) => { res.statusCode = 303; res.setHeader("Location", page); res.end(); };
  if (req.method !== "POST") return retour("/contact");

  let d;
  try { d = await lireCorps(req); } catch { return retour("/contact?erreur=1"); }

  // Piège à robots : ce champ est invisible pour les visiteurs.
  if (d.site_web) return retour("/merci");

  const nom = court(d.nom, 120), entreprise = court(d.entreprise, 120), email = court(d.email, 200);
  const profil = court(d.profil, 40), message = court(d.message, 5000);
  if (!nom || !message || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return retour("/contact?erreur=1");

  // Alerte Telegram via Make (MAKE_WEBHOOK_URL dans Vercel) : un échec ici ne bloque pas le visiteur.
  if (process.env.MAKE_WEBHOOK_URL) {
    try {
      await fetch(process.env.MAKE_WEBHOOK_URL, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ nom, entreprise, email, profil, message }),
      });
    } catch (e) { console.error(e); }
  }

  try {
    await brevo("/smtp/email", {
      sender: { name: "Site eter.ai", email: process.env.SENDER_EMAIL },
      to: [{ email: process.env.CONTACT_TO }],
      replyTo: { email, name: nom },
      subject: `Nouveau message du site : ${nom}${entreprise ? " (" + entreprise + ")" : ""}`,
      htmlContent:
        `<p><b>Nom :</b> ${echap(nom)}<br><b>Entreprise :</b> ${echap(entreprise)}<br>` +
        `<b>Email :</b> ${echap(email)}<br><b>Profil :</b> ${echap(profil)}</p>` +
        `<p>${echap(message).replace(/\n/g, "<br>")}</p>` +
        `<p style="color:#888">Répondez directement à ce mail pour écrire à ${echap(nom)}.</p>`,
    });
  } catch (e) {
    console.error(e);
    return retour("/contact?erreur=1");
  }

  // Ajout à la liste Brevo : un échec ici ne doit pas bloquer le visiteur.
  try {
    await brevo("/contacts", {
      email,
      attributes: { NOM: nom },
      listIds: [Number(process.env.BREVO_LIST_ID)],
      updateEnabled: true,
    });
  } catch (e) { console.error(e); }

  return retour("/merci");
};
