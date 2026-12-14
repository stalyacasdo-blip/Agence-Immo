from random import *    # pour le hasard
import matplotlib.pyplot as plt    # pour les courbes

# les stratégies possibles pour un couple
STRATEGIES = ["veut_garcon", "veut_fille"]

class Individu:    # classe d'une personne
    def __init__(self, sexe):    # initialise l'individu
        assert sexe in ("h", "f"), "Le sexe est h ou f"    # vérifie le sexe
        self.__sexe = sexe    # le sexe ("h" ou "f")

    def get_sexe(self):    # récupère le sexe
        return self.__sexe    # renvoie le sexe


class Couple:    # classe d'un couple
    def __init__(self, strategie, parent1, parent2):    # initialise le couple
        assert parent1.get_sexe() != parent2.get_sexe(), "Il doit y avoir un père et une mère afin de faire un couple"    # vérifie qu'il y a un h et une f
        assert strategie in STRATEGIES, "La stratégie doit être parmi : " + str(STRATEGIES)    # vérifie la stratégie
        self.__strategie = strategie    # la stratégie du couple
        self.__parent1 = parent1    # parent 1
        self.__parent2 = parent2    # parent 2

    def get_parent1(self):    # récupère le parent 1
        return self.__parent1    # renvoie le parent 1

    def get_parent2(self):    # récupère le parent 2
        return self.__parent2    # renvoie le parent 2

    def get_strategie(self):    # récupère la stratégie
        return self.__strategie    # renvoie la stratégie

    def reproduction(self):    # fait un enfant
        return Individu(choice(["h", "f"]))    # enfant avec 50% garçon, 50% fille

    def reproduction_enfants_voulu(self, sexe):    # fait des enfants jusqu'au sexe voulu
        liste = []    # liste des enfants
        nb_enfants = 1    # compteur (1 car il y a toujours un premier enfant)
        liste.append(self.reproduction())    # premier enfant
        while liste[nb_enfants - 1].get_sexe() != sexe and randint(1, 10) > 3:    # tant que le dernier enfant a pas le bon sexe (70% de chance de continuer)
            nb_enfants += 1    # +1 enfant
            liste.append(self.reproduction())    # on ajoute l'enfant
        return liste    # renvoie les enfants

    def appliquer_strategie(self):    # applique la stratégie du couple
        if self.__strategie == "veut_garcon":    # stratégie : on veut un garçon
            return self.reproduction_enfants_voulu("h")    # on fait des enfants jusqu'à avoir un garçon
        elif self.__strategie == "veut_fille":    # stratégie : on veut une fille
            return self.reproduction_enfants_voulu("f")    # on fait des enfants jusqu'à avoir une fille


######################
##### Génération #####
######################

class Generation:    # classe génération
    def __init__(self, nb_individus):    # initialise la génération
        assert nb_individus > 1    # vérifie qu'il y a au moins 2 individus
        self.__nb_individus = nb_individus    # nombre d'individus
        self.__population_f = []    # liste des femmes
        self.__population_h = []    # liste des hommes
        self.__population_couple = []    # liste des couples
        self.__enfants = []    # liste de tous les enfants

    def get_nb_individus(self):    # récupère le nombre d'individus
        return self.__nb_individus    # renvoie le nombre d'individus

    def get_population_f(self):    # récupère la liste des femmes
        return self.__population_f    # renvoie la liste des femmes

    def get_population_h(self):    # récupère la liste des hommes
        return self.__population_h    # renvoie la liste des hommes

    def get_population_couple(self):    # récupère la liste des couples
        return self.__population_couple    # renvoie la liste des couples

    def get_enfants(self):    # récupère la liste des enfants
        return self.__enfants    # renvoie la liste des enfants

    def Gen0(self, sexe_ratio_f):    # crée la première génération
        assert 0 <= sexe_ratio_f <= 100    # limite le ratio entre 0 et 100
        indiv_f = self.__nb_individus * sexe_ratio_f // 100    # calcule le nombre de femmes
        indiv_h = self.__nb_individus - indiv_f    # calcule le nombre d'hommes

        for k in range(indiv_f):    # pour chaque femme
            self.__population_f.append(Individu("f"))    # ajoute une femme

        for k in range(indiv_h):    # pour chaque homme
            self.__population_h.append(Individu("h"))    # ajoute un homme

    def get_nb_h(self):    # récupère le nombre d'hommes
        return len(self.__population_h)    # renvoie le nombre d'hommes

    def get_nb_f(self):    # récupère le nombre de femmes
        return len(self.__population_f)    # renvoie le nombre de femmes

    def formation_couple(self, strategie):    # forme les couples avec une stratégie
        liste_h = list(self.__population_h)    # copie la liste des hommes
        liste_f = list(self.__population_f)    # copie la liste des femmes
        nb_couples = min(len(liste_h), len(liste_f))    # on prend le minimum des deux
        for k in range(nb_couples):    # pour chaque couple possible
            h = liste_h.pop(randint(0, len(liste_h) - 1))    # on prend un homme au hasard
            f = liste_f.pop(randint(0, len(liste_f) - 1))    # on prend une femme au hasard
            self.__population_couple.append(Couple(strategie, h, f))    # on crée le couple avec la stratégie

    def faire_enfants(self):    # tous les couples font des enfants selon leur stratégie
        self.__enfants = []    # on vide la liste des enfants
        for couple in self.__population_couple:    # pour chaque couple
            enfants_couple = couple.appliquer_strategie()    # le couple applique sa stratégie
            self.__enfants.extend(enfants_couple)    # on ajoute les enfants à la liste

    def stats_enfants(self):    # calcule les statistiques des enfants
        nb_garcons = 0    # compteur de garçons
        nb_filles = 0    # compteur de filles
        for enfant in self.__enfants:    # pour chaque enfant
            if enfant.get_sexe() == "h":    # si c'est un garçon
                nb_garcons += 1    # +1 garçon
            else:    # sinon c'est une fille
                nb_filles += 1    # +1 fille
        return nb_garcons, nb_filles    # renvoie le nombre de garçons et de filles


####################
##### Courbes ######
####################

def simulation(strategie, nb_individus, nb_generations):    # simule plusieurs générations
    ratios_garcons = []    # liste des ratios de garçons par génération
    for i in range(nb_generations):    # pour chaque génération
        gen = Generation(nb_individus)    # on crée une génération
        gen.Gen0(50)    # 50% de femmes au départ
        gen.formation_couple(strategie)    # on forme les couples
        gen.faire_enfants()    # les couples font des enfants
        garcons, filles = gen.stats_enfants()    # on récupère les stats
        total = garcons + filles    # nombre total d'enfants
        if total > 0:    # si il y a des enfants
            ratios_garcons.append(garcons / total * 100)    # on ajoute le ratio de garçons
        else:    # sinon pas d'enfants
            ratios_garcons.append(50)    # on met 50% par défaut
    return ratios_garcons    # renvoie les ratios


def courbe_strategies(nb_individus, nb_generations):    # trace les 2 courbes
    generations = list(range(1, nb_generations + 1))    # liste [1, 2, 3, ..., nb_generations]

    ratios_garcon = simulation("veut_garcon", nb_individus, nb_generations)    # simule la stratégie veut_garcon
    ratios_fille = simulation("veut_fille", nb_individus, nb_generations)    # simule la stratégie veut_fille

    plt.figure(figsize=(10, 6))    # crée une figure de 10x6
    plt.plot(generations, ratios_garcon, color="blue", label="veut_garcon", linewidth=2)    # courbe bleue pour veut_garcon
    plt.plot(generations, ratios_fille, color="deeppink", label="veut_fille", linewidth=2)    # courbe rose pour veut_fille
    plt.axhline(y=50, color="gray", linestyle="--", label="50%")    # ligne de référence à 50%
    plt.xticks(generations)    # force les nombres entiers sur l'axe X
    plt.xlabel("Numéro de la génération")    # légende axe X
    plt.ylabel("Ratio des sexes (%)")    # légende axe Y
    plt.title("Ratio des sexes selon la stratégie de reproduction")    # titre du graphique
    plt.legend()    # affiche la légende
    plt.grid(True)    # affiche la grille
    plt.savefig("courbe_strategies.png")    # sauvegarde l'image
    plt.show()    # affiche le graphique
    print("Courbe sauvegardée dans courbe_strategies.png")    # message de confirmation


#####################
###### Console ######
#####################

print("=== Simulation de 100 individus ===")    # titre
print()    # saut de ligne

for strat in STRATEGIES:    # pour chaque stratégie
    print("--- Stratégie :", strat, "---")    # affiche la stratégie
    gen = Generation(100)    # on crée une génération de 100 individus
    gen.Gen0(50)    # 50% de femmes
    gen.formation_couple(strat)    # on forme les couples avec cette stratégie
    gen.faire_enfants()    # les couples font des enfants
    garcons, filles = gen.stats_enfants()    # on récupère les stats
    total = garcons + filles    # nombre total d'enfants
    print("Couples :", len(gen.get_population_couple()), "| Enfants :", total, "| Garçons :", garcons, "| Filles :", filles)    # affiche les stats
    if total > 0:    # si il y a des enfants
        print("Ratio garçons :", round(garcons / total * 100, 1), "%")    # affiche le ratio
    print()    # saut de ligne

courbe_strategies(100, 20)    # trace les courbes sur 20 générations
