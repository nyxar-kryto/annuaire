# Annuaire des anciens étudiants - UIYA
# Création de la base de données (6 tables du cahier des charges)
# Python 3 : sqlite3 est déjà inclus, rien à installer.

import sqlite3

connexion = sqlite3.connect("annuaire.db")
curseur = connexion.cursor()

# Active la vérification des clés étrangères (désactivée par défaut dans SQLite)
curseur.execute("PRAGMA foreign_keys = ON")

# ---------- 2.1 UTILISATEUR ----------
curseur.execute("""
CREATE TABLE IF NOT EXISTS utilisateur (
    id_utilisateur    INTEGER PRIMARY KEY AUTOINCREMENT,
    email             TEXT NOT NULL UNIQUE,
    mot_de_passe_hash TEXT NOT NULL,
    role              TEXT NOT NULL
        CHECK (role IN ('ADMINISTRATEUR', 'ANCIEN_ETUDIANT', 'ETUDIANT_ACTUEL')),
    statut_compte     TEXT NOT NULL DEFAULT 'EN_ATTENTE_VALIDATION'
        CHECK (statut_compte IN ('EN_ATTENTE_VALIDATION', 'ACTIF', 'REJETE', 'DESACTIVE')),
    email_verifie     INTEGER NOT NULL DEFAULT 0 CHECK (email_verifie IN (0, 1)),
    date_creation     TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    date_mise_a_jour  TEXT
)
""")

# ---------- 2.3 FILIERE ----------
curseur.execute("""
CREATE TABLE IF NOT EXISTS filiere (
    id_filiere      INTEGER PRIMARY KEY AUTOINCREMENT,
    libelle_filiere TEXT NOT NULL UNIQUE,
    description     TEXT
)
""")

# ---------- 2.4 PROMOTION ----------
curseur.execute("""
CREATE TABLE IF NOT EXISTS promotion (
    id_promotion      INTEGER PRIMARY KEY AUTOINCREMENT,
    annee_debut       INTEGER NOT NULL,
    annee_fin         INTEGER NOT NULL,
    libelle_promotion TEXT NOT NULL UNIQUE,
    CHECK (annee_fin >= annee_debut)
)
""")

# ---------- 2.5 DIPLOME ----------
curseur.execute("""
CREATE TABLE IF NOT EXISTS diplome (
    id_diplome      INTEGER PRIMARY KEY AUTOINCREMENT,
    libelle_diplome TEXT NOT NULL,
    niveau          TEXT NOT NULL,
    description     TEXT
)
""")

# ---------- 2.2 ANCIEN_ETUDIANT ----------
curseur.execute("""
CREATE TABLE IF NOT EXISTS ancien_etudiant (
    id_ancien                 INTEGER PRIMARY KEY AUTOINCREMENT,
    id_utilisateur            INTEGER NOT NULL UNIQUE,
    identifiant_permanent     TEXT NOT NULL UNIQUE,
    nom                       TEXT NOT NULL,
    prenom                    TEXT NOT NULL,
    telephone                 TEXT,
    photo                     TEXT,
    etablissement             TEXT NOT NULL DEFAULT 'UIYA',
    situation_professionnelle TEXT,
    secteur_activite          TEXT,
    entreprise                TEXT,
    poste                     TEXT,
    competences               TEXT,
    lien_linkedin             TEXT,
    lien_portfolio            TEXT,
    visibilite_profil         TEXT NOT NULL DEFAULT 'PRIVE'
        CHECK (visibilite_profil IN ('PRIVE', 'MEMBRES', 'PUBLIC')),
    FOREIGN KEY (id_utilisateur) REFERENCES utilisateur (id_utilisateur)
)
""")

# ---------- 2.6 PARCOURS_ACADEMIQUE ----------
curseur.execute("""
CREATE TABLE IF NOT EXISTS parcours_academique (
    id_parcours     INTEGER PRIMARY KEY AUTOINCREMENT,
    id_ancien       INTEGER NOT NULL,
    id_filiere      INTEGER NOT NULL,
    id_promotion    INTEGER NOT NULL,
    id_diplome      INTEGER NOT NULL,
    annee_obtention INTEGER NOT NULL,
    FOREIGN KEY (id_ancien)    REFERENCES ancien_etudiant (id_ancien),
    FOREIGN KEY (id_filiere)   REFERENCES filiere (id_filiere),
    FOREIGN KEY (id_promotion) REFERENCES promotion (id_promotion),
    FOREIGN KEY (id_diplome)   REFERENCES diplome (id_diplome)
)
""")

# ---------- DONNÉES DE TEST FICTIVES ----------
# (le mot de passe ci-dessous est un faux hash : en vrai, le hachage bcrypt
#  sera fait par l'application, jamais de mot de passe en clair)
curseur.execute("INSERT INTO filiere (libelle_filiere) VALUES ('Informatique')")
curseur.execute("INSERT INTO filiere (libelle_filiere) VALUES ('Gestion')")

curseur.execute("INSERT INTO promotion (annee_debut, annee_fin, libelle_promotion) VALUES (2020, 2023, 'Promotion 2020-2023')")
curseur.execute("INSERT INTO promotion (annee_debut, annee_fin, libelle_promotion) VALUES (2021, 2024, 'Promotion 2021-2024')")

curseur.execute("INSERT INTO diplome (libelle_diplome, niveau) VALUES ('Licence en Informatique', 'Licence')")
curseur.execute("INSERT INTO diplome (libelle_diplome, niveau) VALUES ('Master en Génie Logiciel', 'Master')")

curseur.execute("""INSERT INTO utilisateur (email, mot_de_passe_hash, role, statut_compte, email_verifie)
                   VALUES ('admin@uiya.test', 'HASH_FICTIF_1', 'ADMINISTRATEUR', 'ACTIF', 1)""")
curseur.execute("""INSERT INTO utilisateur (email, mot_de_passe_hash, role, statut_compte, email_verifie)
                   VALUES ('awa.kone@test.ci', 'HASH_FICTIF_2', 'ANCIEN_ETUDIANT', 'ACTIF', 1)""")
curseur.execute("""INSERT INTO utilisateur (email, mot_de_passe_hash, role)
                   VALUES ('yao.kouame@test.ci', 'HASH_FICTIF_3', 'ANCIEN_ETUDIANT')""")

curseur.execute("""INSERT INTO ancien_etudiant
    (id_utilisateur, identifiant_permanent, nom, prenom, secteur_activite, entreprise, poste, visibilite_profil)
    VALUES (2, 'UIYA-0001', 'Koné', 'Awa', 'Banque', 'Banque Exemple', 'Analyste', 'MEMBRES')""")
curseur.execute("""INSERT INTO ancien_etudiant
    (id_utilisateur, identifiant_permanent, nom, prenom)
    VALUES (3, 'UIYA-0002', 'Kouamé', 'Yao')""")

curseur.execute("""INSERT INTO parcours_academique
    (id_ancien, id_filiere, id_promotion, id_diplome, annee_obtention)
    VALUES (1, 1, 1, 1, 2023)""")

connexion.commit()

# ---------- VÉRIFICATION : recherche d'un ancien étudiant ----------
curseur.execute("""
SELECT a.nom, a.prenom, f.libelle_filiere, p.libelle_promotion, d.libelle_diplome
FROM ancien_etudiant a
JOIN utilisateur u          ON u.id_utilisateur = a.id_utilisateur
JOIN parcours_academique pa ON pa.id_ancien = a.id_ancien
JOIN filiere f              ON f.id_filiere = pa.id_filiere
JOIN promotion p            ON p.id_promotion = pa.id_promotion
JOIN diplome d              ON d.id_diplome = pa.id_diplome
WHERE u.statut_compte = 'ACTIF'
""")
print(curseur.fetchall())

connexion.close()
