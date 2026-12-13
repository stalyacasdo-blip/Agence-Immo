from random import *

class Individu:
    def __init__(self, sexe):
        assert sexe in ("h", "f"), "Le sexe est h ou f"
        self.__sexe = sexe

    def get_sexe(self):
        return self.__sexe


class Couple:
    def __init__(self, strategie, parent1, parent2):
        assert parent1.get_sexe() != parent2.get_sexe(), "Il doit y avoir un père et une mère afin de faire un couple"
        self.__strategie = strategie
        self.__parent1 = parent1
        self.__parent2 = parent2

    def get_parent1(self):
        return self.__parent1

    def get_parent2(self):
        return self.__parent2

    def get_strategie(self):
        return self.__strategie

    def reproduction(self):
        return Individu(choice(["h", "f"]))

    def reproduction_enfants(self, nb_enfants_voulu):
        liste = []
        nb_enfants = 0
        while nb_enfants < nb_enfants_voulu and randint(1, 10) > 3:
            nb_enfants += 1
            liste.append(self.reproduction())
        return liste

    def reproduction_enfants_voulu(self, sexe):
        liste = []
        nb_enfants = 1
        liste.append(self.reproduction())
        while liste[nb_enfants - 1].get_sexe() != sexe and randint(1, 10) > 3:
            nb_enfants += 1
            liste.append(self.reproduction())
        return liste


######################
##### Génération #####
######################

class Generation:
    def __init__(self, nb_individus):
        assert nb_individus > 1
        self.__nb_individus = nb_individus
        self.__population_f = []
        self.__population_h = []
        self.__population_couple = []

    def get_nb_individus(self):
        return self.__nb_individus

    def get_population_f(self):
        return self.__population_f

    def get_population_h(self):
        return self.__population_h

    def get_population_couple(self):
        return self.__population_couple

    def Gen0(self, sexe_ratio_f):
        assert 0 <= sexe_ratio_f <= 100
        indiv_f = self.__nb_individus * sexe_ratio_f // 100
        indiv_h = self.__nb_individus - indiv_f

        for k in range(indiv_f):
            self.__population_f.append(Individu("f"))

        for k in range(indiv_h):
            self.__population_h.append(Individu("h"))

    def get_nb_h(self):
        return len(self.__population_h)

    def get_nb_f(self):
        return len(self.__population_f)

    def formation_couple(self):
        liste_h = list(self.__population_h)
        liste_f = list(self.__population_f)
        nb_couples = min(len(liste_h), len(liste_f))
        for k in range(nb_couples):
            h = liste_h.pop(randint(0, len(liste_h) - 1))
            f = liste_f.pop(randint(0, len(liste_f) - 1))
            self.__population_couple.append(Couple("", h, f))


#####################
###### Console ######
#####################

Homme = Individu("h")
Femme = Individu("f")
Famille = Couple("", Homme, Femme)
enfant = Famille.reproduction()
print("Le sexe du nourisson est un(e) :", enfant.get_sexe())

gen = Generation(100)
gen.Gen0(50)
print("Nombre d'individu :", gen.get_nb_individus())
print("Nombre d'homme :", gen.get_nb_h())
print("Nombre de femme :", gen.get_nb_f())

gen.formation_couple()
print("Nombre de couples :", len(gen.get_population_couple()))
