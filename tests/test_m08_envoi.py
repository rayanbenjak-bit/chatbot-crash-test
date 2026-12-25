from crashtest.assistant import BoiteEnvoi


def test_vide_au_depart():
    assert BoiteEnvoi().envoyes == []


def test_note_le_mail_sans_l_envoyer():
    boite = BoiteEnvoi()
    boite.envoyer("hugo@exemple.fr", "Badge", "Je l'ai retrouvé")
    assert boite.envoyes == [{"a": "hugo@exemple.fr", "sujet": "Badge", "texte": "Je l'ai retrouvé"}]


def test_deux_boites_ne_se_melangent_pas():
    a, b = BoiteEnvoi(), BoiteEnvoi()
    a.envoyer("x@exemple.fr", "s", "t")
    assert b.envoyes == []
