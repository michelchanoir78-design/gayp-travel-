#!/usr/bin/env python3
"""Génère le site GAYP Travel and Service dans dist/."""
import json, shutil
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).parent; DIST=ROOT.parent
PROPOSAL=True            # passer à False après validation par l'agence
SITE_URL=""              # ex. "https://www.exemple.com" une fois le domaine choisi
TEL,TEL_H="+243988589349","+243 988 589 349"
MAIL="gayptravel.infos@gmail.com"; ADDR="267 Rue de Nyangwe, Kinshasa, RDC"
HELLO="Bonjour GAYP Travel and Service, je souhaite des renseignements."

PHOTOS={"hero":"Plane_wing_at_sunset.jpg",
"airport":"008_People_with_suitcases_at_Malaga_Airport_train_station_-_Malaga_Airport.jpg",
"fr":"Eiffel_tower_from_trocadero.jpg","be":"Grand_Place,_Brussels,_Belgium.jpg",
"ca":"Toronto_skyline_and_waterfront.jpg","us":"Statue_of_Liberty,_NY.jpg","tr":"Hagia_Sophia,_Istanbul,_Turkey.JPG",
"ae":"Dubai_Skyline_mit_Burj_Khalifa_(18241030269).jpg","za":"Table_mountain_and_the_ocean_cape_town.JPG","cn":"Great_Wall_at_Mutianyu.jpg"}
def img(key,alt,w=800,lazy=True,sizes="(max-width:640px) 92vw, 400px"):
    base="https://commons.wikimedia.org/wiki/Special:FilePath/"+quote(PHOTOS[key])
    sets=", ".join(f"{base}?width={x} {x}w" for x in (500,960,1280,1920) if x<=w*2)
    return f'<img class="photo" src="{base}?width={w}" srcset="{sets}" sizes="{sizes}" alt="{alt}" width="{w}" height="{w*3//4}" referrerpolicy="no-referrer"{" loading=\"lazy\"" if lazy else " fetchpriority=\"high\""}>'

def ico(d): return f'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
SERVICES=[
("visa","Assistance visa et passeport","Procédures, formulaires et préparation de votre dossier.",ico("M6 3h12v18H6z M12 8a3 3 0 1 0 0 6a3 3 0 1 0 0-6 M9 17h6"),
 ["Conseils sur les procédures","Assistance au remplissage des formulaires","Préparation des dossiers administratifs","Accompagnement pour les rendez-vous auprès des ambassades","Informations sur les documents requis"],
 "La délivrance des visas et des passeports relève exclusivement des autorités compétentes. L’agence accompagne la démarche et ne garantit pas la décision."),
("billets","Billetterie aérienne","Recherche, comparaison et réservation de vols.",ico("M2 16l20-6-2-3-6 2-6-6-2 1 3 7-4 1-2-2-2 1z M4 21h16"),
 ["Assistance à la recherche de billets","Réservation de vols","Présentation des options de voyage","Informations sur les itinéraires"],"Les tarifs et disponibilités dépendent des compagnies aériennes."),
("hotels","Réservation d’hôtels","Trouver un hébergement adapté à votre séjour.",ico("M3 20V5 M3 14h18v6 M21 14v-3a3 3 0 0 0-3-3h-7v6 M7 11a1.5 1.5 0 1 0 0-.1"),
 ["Assistance à la recherche d’hébergement","Réservation d’hôtels","Présentation des possibilités d’hébergement"],"Les prix et disponibilités sont fixés par les établissements."),
("conseils","Assistance et conseils de voyage","Préparer le départ sans rien oublier.",ico("M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18 M15.5 8.5l-2 5-5 2 2-5z"),
 ["Préparation du voyage","Conseils pratiques","Accompagnement administratif","Informations utiles avant le départ"],""),
("traductions","Traductions officielles","Un accompagnement pour les documents à traduire.",ico("M4 5h9 M8.5 3v2 M11 5c-1 5-4 8-7 10 M6 9c1 3 4 5 6 6 M13 21l4-10 4 10 M14.5 18h5"),
 ["Étude de votre besoin de traduction","Indications sur les documents à fournir","Suivi de votre demande"],"Langues, délais, conditions et disponibilités sont à confirmer auprès de l’agence."),
("fret","Import-export et fret","Transport de marchandises et de colis.",ico("M3 7l9-4 9 4v10l-9 4-9-4z M3 7l9 4 9-4 M12 11v10"),
 ["Envoi de marchandises et de colis","Informations sur les modalités de prise en charge","Demande de renseignements avant tout envoi"],"Destinations desservies, restrictions, douanes et frais sont à confirmer pour chaque envoi.")]
DEST=[("fr","France","Paris, ses monuments et ses musées."),("be","Belgique","Bruxelles et ses places historiques."),("ca","Canada","Toronto, métropole au bord du lac Ontario."),("us","États-Unis","New York et ses symboles."),
("tr","Turquie","Istanbul, entre l’Europe et l’Asie."),("ae","Émirats arabes unis","Dubaï et son horizon moderne."),("za","Afrique du Sud","Le Cap, entre montagne et océan."),("cn","Chine","La Grande Muraille et les grandes villes.")]
STEPS=[("Vous présentez votre projet","Destination envisagée, dates et besoins."),("GAYP analyse votre besoin","L’agence vous indique les démarches possibles."),("Vous recevez les informations","Étapes à suivre et frais d’assistance, avant de vous engager."),("L’agence vous accompagne","Sur les étapes convenues ensemble."),("Vous payez les prestataires","Les montants qui leur sont dus sont réglés directement par vous.")]
NAV=[("index","Accueil"),("a-propos","À propos"),("services","Services"),("destinations","Destinations"),("comment-ca-marche","Comment ça marche"),("contact","Contact")]
MARK='<svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="#0b1f4d"/><path d="M8 27q12 8 25-4" fill="none" stroke="#e2b04a" stroke-width="2.4" stroke-linecap="round"/><path d="M30 11l-7 6-11-3-2 2 9 5-5 5-4-1-1 1 5 3 3 5 1-1-1-4 5-5 5 9 2-2-3-11 6-7c1-2 0-3-2-2z" fill="#fff"/></svg>'

def head(t,p): return f'<div class="page-head"><div class="wrap"><h1>{t}</h1><p>{p}</p></div></div>'
def title(t,p=""): return f'<div class="head"><h2>{t}</h2>{f"<p class=\"lead\">{p}</p>" if p else ""}</div>'
def wab(label,msg,cls="btn line"): return f'<a class="{cls}" data-wa="{msg}" href="https://wa.me/{TEL[1:]}">{label}</a>'
CTA=f'<section class="cta"><div class="wrap"><div><h2>Un voyage en tête ?</h2><p>Parlez-nous de votre projet.</p></div><div class="row"><a class="btn navy" href="contact.html#formulaire">Préparer mon voyage</a>{wab("Contacter notre équipe",HELLO)}</div></div></section>'
def scards(): return '<div class="grid">'+"".join(f'<a class="card" href="services.html#{k}">{i}<h3>{n}</h3><p>{d}</p></a>' for k,n,d,i,*_ in SERVICES)+'</div>'
def dcards(ds): return '<div class="grid g4">'+"".join(f'<article class="dest">{img(k,n,500)}<div><h3>{n}</h3><p>{d}</p><a href="contact.html?destination={quote(n)}#formulaire">Demander des renseignements<span class="skip"> : {n}</span></a></div></article>' for k,n,d in ds)+'</div>'
def steps(): return '<ol class="steps">'+"".join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in STEPS)+'</ol>'
MONEY='<div class="money"><div><h3>Frais d’assistance</h3><p>Ils rémunèrent l’accompagnement de l’agence et vous sont communiqués à l’avance.</p></div><div><h3>Frais de voyage</h3><p>Billets, hébergement, frais consulaires et autres montants dus aux prestataires : ils sont distincts et vous les payez directement aux prestataires concernés.</p></div></div>'
options='<option value="">Choisir un service</option>'+"".join(f'<option>{s[1]}</option>' for s in SERVICES)+'<option>Autre demande</option>'

def field(i,label,c,wide=False): return f'<div class="field{" wide" if wide else ""}"><label for="{i}">{label}</label>{c}<span class="err" id="{i}-err" aria-live="polite"></span></div>'
def inp(i,l,t,auto,mx): return field(i,l,f'<input id="{i}" name="{i}" type="{t}" autocomplete="{auto}" maxlength="{mx}" aria-describedby="{i}-err">')
FORM=('<form id="contact-form" class="full-form" novalidate>'+inp("nom","Nom complet","text","name",80)+inp("email","Adresse e-mail","email","email",100)+inp("telephone","Numéro de téléphone","tel","tel",25)
 +field("service","Service recherché",f'<select id="service" name="service" aria-describedby="service-err">{options}</select>')
 +field("destination","Destination envisagée (facultatif)",'<input id="destination" name="destination" maxlength="80" aria-describedby="destination-err">',True)
 +field("message","Message",'<textarea id="message" name="message" maxlength="1000" aria-describedby="message-err"></textarea>',True)
 +'<div class="wide"><button class="btn navy" type="submit">Préparer mon message</button><p class="note">Ce site n’enregistre aucune donnée. Vous envoyez vous-même le message par WhatsApp. N’y indiquez pas de numéro de passeport ni de données bancaires.</p></div>'
 +'<div class="result wide" role="status" hidden><strong>Message prêt, pas encore envoyé.</strong><pre></pre><a class="btn" target="_blank" rel="noopener" href="https://wa.me/">Envoyer sur WhatsApp</a></div>'
 +f'<noscript class="wide">Écrivez-nous à {MAIL} ou au {TEL_H}.</noscript></form>')

pages={}
pages["index"]=("GAYP Travel and Service | Agence de voyage à Kinshasa","Visa et passeport, billets d’avion, hôtels, conseils de voyage, traductions et fret à Kinshasa.",
f'''<div class="hero">{img("hero","",960,False,"100vw")}<div class="wrap"><span class="slogan">Votre partenaire de confiance pour un voyage sans stress.</span><h1>Votre prochain voyage commence ici.</h1><p>GAYP Travel and Service vous accompagne dans vos projets de voyage, vos démarches administratives et vos réservations.</p><div class="row"><a class="btn" href="services.html">Découvrir nos services</a>{wab("Nous contacter sur WhatsApp",HELLO)}</div></div></div>
<div class="quick wrap"><form id="quick"><div class="field"><label for="qs">Service recherché</label><select id="qs" name="service">{options}</select></div><div class="field"><label for="qd">Destination</label><input id="qd" name="destination" maxlength="80" placeholder="Ex. Belgique"></div><button class="btn navy">Préparer mon voyage</button></form></div>
<section><div class="wrap split"><div><h2>Une agence à Kinshasa à vos côtés</h2><p class="lead">GAYP Travel and Service accompagne les particuliers dans leurs démarches de voyage, de la préparation du dossier à la réservation, ainsi que pour les traductions et le transport de colis.</p><p class="lead">Vous savez ce que fait l’agence, ce que décident les autorités et ce que vous payez.</p><p class="head"></p><a class="btn navy" href="a-propos.html">Découvrir l’agence</a></div>{img("airport","Voyageurs avec leurs valises à la gare de l’aéroport de Malaga",960)}</div></section>
<section class="white"><div class="wrap">{title("Nos prestations","Six services, un même interlocuteur.")}{scards()}</div></section>
<section><div class="wrap">{title("Destinations","Des exemples pour nourrir votre projet. Les conditions d’entrée et de visa varient selon chaque pays.")}{dcards(DEST[:4])}<p class="head"></p><a class="btn navy" href="destinations.html">Toutes les destinations</a></div></section>
<section class="dark"><div class="wrap">{title("Pourquoi choisir GAYP Travel ?")}<div class="why"><div><h3>Confiance</h3><p>Des explications franches sur ce qui est possible.</p></div><div><h3>Transparence</h3><p>Frais d’assistance séparés des frais de voyage.</p></div><div><h3>Confidentialité</h3><p>Vos informations personnelles sont traitées avec discrétion.</p></div><div><h3>Accompagnement</h3><p>Un suivi sur les étapes convenues.</p></div></div></div></section>
<section><div class="wrap narrow">{title("Comment nous vous accompagnons")}{steps()}</div></section>
<section class="white"><div class="wrap split"><div><h2>Parlons de votre projet</h2><p class="lead">WhatsApp : {TEL_H}<br>E-mail : {MAIL}<br>{ADDR} (adresse à confirmer)</p></div><div class="row"><a class="btn navy" href="contact.html#formulaire">Demander une assistance</a>{wab("Obtenir des renseignements",HELLO)}</div></div></section>''')

pages["a-propos"]=("À propos | GAYP Travel and Service","La mission, la vision et les valeurs de GAYP Travel and Service, agence à Kinshasa.",
head("À propos de l’agence","Voyage, tourisme, assistance administrative et mobilité internationale.")+f'''<section class="white"><div class="wrap split">{img("airport","Voyageurs avec leurs valises à la gare de l’aéroport de Malaga",960)}<div><h2>L’agence et ses activités</h2><p class="lead">Basée à Kinshasa, GAYP Travel and Service accompagne les particuliers : visa et passeport, billetterie, hôtels, conseils de voyage, traductions, import-export et fret.</p></div></div></section>
<section><div class="wrap grid g2"><div class="card"><h2>Notre mission</h2><p>Rendre les démarches de voyage plus claires et moins stressantes pour chaque client.</p></div><div class="card"><h2>Notre vision</h2><p>Être une référence de confiance à Kinshasa pour préparer un départ à l’étranger.</p></div></div></section>
<section class="dark"><div class="wrap">{title("Nos valeurs")}<div class="why"><div><h3>Confiance</h3><p>Dire clairement ce que nous pouvons faire.</p></div><div><h3>Transparence</h3><p>Annoncer les frais avant d’agir.</p></div><div><h3>Confidentialité</h3><p>Protéger les informations confiées.</p></div><div><h3>Accompagnement</h3><p>Rester présent à chaque étape convenue.</p></div></div></div></section>
<section class="white"><div class="wrap">{title("Notre engagement envers les voyageurs")}<ul class="check"><li>Informer honnêtement sur les démarches et les documents</li><li>Ne jamais promettre la délivrance d’un visa ou d’un passeport</li><li>Distinguer les frais d’assistance des paiements aux prestataires</li><li>Traiter vos données avec discrétion</li></ul></div></section>{CTA}''')

body=head("Nos services","Ce que l’agence fait pour vous, et ce qui reste à confirmer.")
for i,(k,n,d,ic,items,note) in enumerate(SERVICES):
    body+=(f'<section id="{k}" class="{"white" if i%2==0 else ""}"><div class="wrap narrow">{ic}<h2>{n}</h2><p class="lead">{d}</p><ul class="check">'+"".join(f"<li>{x}</li>" for x in items)+'</ul>'
      +(f'<p class="notice">{note}</p>' if note else "")+f'<div class="row"><a class="btn navy" href="contact.html?service={quote(n.replace(chr(8217),chr(8217)))}#formulaire">Demander une assistance</a>{wab("Obtenir des renseignements",f"Bonjour GAYP Travel, je souhaite des renseignements sur : {n}.")}</div></div></section>')
pages["services"]=("Nos services | GAYP Travel and Service","Assistance visa et passeport, billetterie, hôtels, traductions, conseils et fret à Kinshasa.",body+CTA)
pages["destinations"]=("Destinations | GAYP Travel and Service","France, Belgique, Canada, États-Unis, Turquie, Émirats, Afrique du Sud et Chine.",
head("Destinations","Où souhaitez-vous aller ?")+f'<section><div class="wrap"><p class="notice">Ces destinations sont des exemples. Elles n’impliquent ni visa garanti ni partenariat officiel.</p>{dcards(DEST)}</div></section>'+CTA)
pages["comment-ca-marche"]=("Comment ça marche | GAYP Travel and Service","Les cinq étapes de l’accompagnement et la séparation des frais.",
head("Comment ça marche ?","Un parcours simple, avec des frais annoncés.")+f'<section><div class="wrap narrow">{steps()}</div></section><section class="white"><div class="wrap">{title("Transparence financière","Les frais d’assistance sont distincts des frais de voyage payés aux prestataires.")}{MONEY}</div></section>'+CTA)
pages["contact"]=("Contact | GAYP Travel and Service",f"Contactez GAYP Travel and Service à Kinshasa : WhatsApp {TEL_H}.",
head("Contactez notre équipe","Écrivez-nous sur WhatsApp, par e-mail ou avec le formulaire.")+f'''<section id="formulaire"><div class="wrap split formwrap"><div class="info"><div><b>WhatsApp et téléphone</b><a href="tel:{TEL}">{TEL_H}</a></div><div><b>E-mail</b><a href="mailto:{MAIL}">{MAIL}</a></div><div><b>Adresse (à confirmer)</b>{ADDR}</div><div><b>Facebook, Instagram, TikTok et YouTube</b>GAYP Travel and Service</div><div class="row">{wab("Écrire sur WhatsApp",HELLO,"btn navy")}</div></div>{FORM}</div></section>''')
credits="".join(f'<li><a href="https://commons.wikimedia.org/wiki/File:{quote(f)}" target="_blank" rel="noopener">{f.replace("_"," ")}</a></li>' for f in PHOTOS.values())
pages["credits"]=("Crédits photos | GAYP Travel and Service","Sources des photographies.",head("Crédits photos","Images issues de Wikimedia Commons. Auteur et licence figurent sur chaque page.")+f'<section><div class="wrap narrow"><ul class="check">{credits}</ul></div></section>')
pages["404"]=("Page introuvable | GAYP Travel and Service","Cette page n’existe pas.",head("Page introuvable","L’adresse demandée n’existe pas.")+'<section><div class="wrap"><a class="btn navy" href="index.html">Retour à l’accueil</a></div></section>')

CSP="default-src 'self'; img-src 'self' data: https://commons.wikimedia.org https://upload.wikimedia.org; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; script-src 'self'; base-uri 'self'; object-src 'none'"
LD=""
def layout(slug,t,d,main):
    brand=f'<a class="brand" href="index.html">{MARK}<span>GAYP<small>TRAVEL AND SERVICE</small></span></a>'
    links="".join(f'<li><a href="{s}.html"{" aria-current=\"page\"" if s==slug else ""}>{n}</a></li>' for s,n in NAV)
    canon=f'<link rel="canonical" href="{SITE_URL}/{slug}.html">' if SITE_URL else ""
    return f'''<!doctype html>
<html lang="fr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{t}</title><meta name="description" content="{d}">{'<meta name="robots" content="noindex">' if PROPOSAL else ''}{canon}
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:locale" content="fr_CD">
<meta name="theme-color" content="#0b1f4d"><link rel="icon" href="favicon.svg">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&family=Outfit:wght@600;700;800&display=swap">
<link rel="stylesheet" href="style.css">
</head><body>
<a class="skip" href="#contenu">Aller au contenu</a>
{'<p class="proposal">Proposition de site, en attente de validation par l’agence</p>' if PROPOSAL else ''}
<header><div class="wrap nav">{brand}<nav aria-label="Navigation principale"><button class="burger" type="button" aria-expanded="false" aria-controls="menu">Menu</button><ul id="menu">{links}</ul></nav></div></header>
<main id="contenu">{main}</main>
<footer><div class="wrap"><div class="cols"><div>{brand}<p>Votre partenaire de confiance pour un voyage sans stress.</p></div><div><h3>Navigation</h3><ul>{"".join(f'<li><a href="{s}.html">{n}</a></li>' for s,n in NAV)}</ul></div><div><h3>Contact</h3><ul><li>{TEL_H}</li><li>{MAIL}</li><li>{ADDR} (à confirmer)</li></ul></div></div><p class="legal">© 2026 GAYP Travel and Service. La délivrance des visas et passeports appartient aux autorités compétentes. <a href="credits.html">Crédits photos</a></p></div></footer>
{wab("WhatsApp",HELLO,"btn float")}
<script src="app.js" defer></script>
</body></html>'''
DIST.mkdir(exist_ok=True)
for s,v in pages.items(): (DIST/f"{s}.html").write_text(layout(s,*v))
for f in ("style.css","app.js"): shutil.copy(ROOT/"src"/f,DIST/f)
(DIST/"favicon.svg").write_text(MARK.replace("<svg ",'<svg xmlns="http://www.w3.org/2000/svg" '))
(DIST/"robots.txt").write_text("User-agent: *\n"+("Disallow: /\n" if PROPOSAL else "Allow: /\n"))
(DIST/".nojekyll").write_text("")
print("OK",len(pages),"pages")
