import json
import os

class SaveManager:
    def __init__(self, filename="best_scores.json"):
        self.filename = filename
        self.best_scores = self.load_scores()

    def load_scores(self):
        """Charger les meilleurs scores depuis le fichier JSON"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                # Si erreur de lecture, retourner scores par defaut
                return {"best_coins": 0, "best_artifacts": 0}
        else:
            # Fichier n'existe pas, retourner scores par defaut
            return {"best_coins": 0, "best_artifacts": 0}

    def save_scores(self):
        """Sauvegarder les meilleurs scores dans le fichier JSON"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.best_scores, f, indent=4, ensure_ascii=False)
        except:
            pass  # Si erreur, ne rien faire

    def update_best_scores(self, coins, artifacts):
        """Mettre a jour les meilleurs scores si necessaire"""
        updated = False

        if coins > self.best_scores["best_coins"]:
            self.best_scores["best_coins"] = coins
            updated = True

        if artifacts > self.best_scores["best_artifacts"]:
            self.best_scores["best_artifacts"] = artifacts
            updated = True

        # Sauvegarder seulement si un record a ete battu
        if updated:
            self.save_scores()

        return updated

    def get_best_coins(self):
        """Retourner le meilleur score de pieces"""
        return self.best_scores["best_coins"]

    def get_best_artifacts(self):
        """Retourner le meilleur score d'artefacts"""
        return self.best_scores["best_artifacts"]

    def reset_scores(self):
        """Reinitialiser les scores (optionnel)"""
        self.best_scores = {"best_coins": 0, "best_artifacts": 0}
        self.save_scores()
