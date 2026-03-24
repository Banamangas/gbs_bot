"""
Translation system for the Discord Great Buildings Bot.
Handles French translations for all text and GB names.
"""

from typing import Dict, Optional

# French translations for all bot text
FRENCH_TRANSLATIONS = {
    # Command descriptions
    "Get information about a Great Building": "Obtenir des informations sur un Grand Monument",
    "List Great Buildings, optionally filtered by age": "Lister les Grands Monuments, optionnellement filtrés par âge",
    "Show specific level cost and rewards for a Great Building": "Afficher le coût et les récompenses d'un niveau spécifique pour un Grand Monument",
    "Calculate FP investment profitability for a range of levels": "Calculer la rentabilité d'investissement en FP pour une plage de niveaux",
    
    # Command parameters
    "Name of the Great Building": "Nom du Grand Monument",
    "Filter by age (optional)": "Filtrer par âge (optionnel)",
    "Level to display (1-based)": "Niveau à afficher",
    "Starting level (1-based)": "Niveau de départ (Inclus)",
    "Ending level (inclusive)": "Niveau de fin (Inclus)",
    "FP value ratio (default: 1.9, range: 0.0-2.0)": "Ratio Arche (défaut: 1.9, plage: 0.0-2.0)",
    
    # Error messages
    "Great Building '{}' not found": "Grand Monument '{}' introuvable",
    "Level {} not found for Great Building '{}'": "Niveau {} introuvable pour le Grand Monument '{}'",
    "No reward data found for {} level {}": "Aucune donnée de récompense trouvée pour {} niveau {}",
    "Ratio must be between 0.0 and 2.0": "Le ratio doit être entre 0.0 et 2.0",
    "From level must be less than or equal to to level": "Le niveau de départ doit être inférieur ou égal au niveau de fin",
    "Levels must be 1 or higher": "Les niveaux doivent être 1 ou plus",
    "Level {} not available for {}. Maximum level is {}": "Niveau {} non disponible pour {}. Le niveau maximum est {}",
    "Age '{}' not found. Available ages:": "Âge '{}' introuvable. Âges disponibles:",
    "Great Building '{}' not found. Did you mean one of these?": "Grand Monument '{}' introuvable. Vouliez-vous dire l'un de ceux-ci?",
    "An error occurred: {}": "Une erreur s'est produite: {}",
    
    # Embed titles and fields
    "Investment Analysis": "Analyse d'Investissement",
    "Level Range": "Plage de Niveaux",
    "total available": "total disponible",
    "levels": "niveaux",
    "Levels {} to {} ({} levels)": "Niveaux {} à {} ({} niveaux)",
    "Ratio": "Ratio",
    "Total Cost": "Coût Total",
    "FPs saved": "PFs économisés",
    "User Cost": "Coût Utilisateur",
    "Total Bonus Rewards per Position": "Total des Récompenses Bonus par Place",
    "Level Cost": "Coût du Niveau",
    "Rewards": "Récompenses",
    "Cost": "Coût",
    "Great Buildings": "Grands Monuments",
    "Total": "Total",
    "Great Buildings ({})": "Grands Monuments ({})",
    "GBs {}-{}": "GB {}-{}",
    
    # Age names (these might need adjustment based on actual game translations)
    "NoAge": "Sans Âge",
    "BronzeAge": "Âge de Bronze",
    "IronAge": "Âge du Fer",
    "EarlyMiddleAges": "Haut Moyen Âge",
    "HighMiddleAges": "Moyen Âge Classique",
    "LateMiddleAges": "Renaissance",
    "ColonialAge": "Âge Colonial",
    "IndustrialAge": "Âge Industriel",
    "ProgressiveEra": "Ère Progressiste",
    "ModernEra": "Ère Moderne",
    "PostmodernEra": "Ère Postmoderne",
    "ContemporaryEra": "Ère Contemporaine",
    "Tomorrow": "Demain",
    "TheFuture": "Futur",
    "ArcticFuture": "Futur Arctique",
    "OceanicFuture": "Futur Océanique",
    "VirtualFuture": "Futur Virtuel",
    "SpaceAgeMars": "Ere spatiale - Mars",
    "SpaceAgeAsteroidBelt": "Ere spatiale - Ceinture d'Astéroïdes",
    "SpaceAgeVenus": "Ere spatiale - Vénus",
    "SpaceAgeJupiterMoon": "Ere spatiale - Lune de Jupiter",
    "SpaceAgeTitan": "Ere spatiale - Titan",
    "SpaceAgeSpaceHub": "Ere spatiale - Hub Spatial",
    
    # Other text
    "Medals": "Médailles",
    "Unknown": "Inconnu",
    "Loaded {} Great Buildings from {}": "Chargé {} Grands Monuments depuis {}",
    "GB data and calculator initialized successfully!": "Données GB et calculateur initialisés avec succès!",
    "Synced {} command(s)": "{} commande(s) synchronisée(s)",
    "Failed to sync commands: {}": "Échec de la synchronisation des commandes: {}",
    "Error: DISCORD_TOKEN not found in environment variables": "Erreur: DISCORD_TOKEN introuvable dans les variables d'environnement",
    "Please create a .env file with your Discord bot token": "Veuillez créer un fichier .env avec votre token de bot Discord",
    "Error: Invalid Discord token": "Erreur: Token Discord invalide",
    "Error starting bot: {}": "Erreur de démarrage du bot: {}",
}

# GB name translations (French names for Great Buildings)
# This is a first translation that can be manually corrected
GB_NAME_TRANSLATIONS = {
    "Observatory": "Observatoire",
    "Temple_of_Relics": "Temple des Reliques",
    "Oracle_of_Delphi": "Oracle de Delphes",
    "Galata_Tower": "Tour de Galata",
    "Tower_of_Babel": "Tour de Babel",
    "Statue_of_Zeus": "Statue de Zeus",
    "Colosseum": "Colisée",
    "Lighthouse_of_Alexandria": "Phare d'Alexandrie",
    "Hagia_Sophia": "Hagia Sophia",
    "Cathedral_of_Aachen": "Cathédrale d'Aix-la-Chapelle",
    "St_Mark_s_Basilica": "Basilique Saint-Marc",
    "Notre_Dame": "Notre-Dame",
    "Saint_Basil_s_Cathedral": "Cathédrale Saint-Basile",
    "Castel_del_Monte": "Castel del Monte",
    "Deal_Castle": "Château de Deal",
    "Frauenkirche_of_Dresden": "Frauenkirche de Dresde",
    "Capitol": "Capitole",
    "Royal_Albert_Hall": "Royal Albert Hall",
    "Chateau_Frontenac": "Château Frontenac",
    "Alcatraz": "Alcatraz",
    "Space_Needle": "Space Needle",
    "Atomium": "Atomium",
    "Cape_Canaveral": "Cap Canaveral",
    "The_Habitat": "L'Habitat",
    "Lotus_Temple": "Temple du Lotus",
    "Innovation_Tower": "Tour de l'Innovation",
    "Truce_Tower": "Tour de la Trêve",
    "Voyager_V1": "Voyager V1",
    "The_Arc": "L'Arche",
    "Rain_Forest_Project": "Forêt Tropicale",
    "Gaea_Statue": "Statue de Gaïa",
    "Arctic_Orangery": "Orangerie Arctique",
    "Seed_Vault": "Chambre forte des Graines",
    "Atlantis_Museum": "Musée d'Atlantide",
    "The_Kraken": "Le Kraken",
    "The_Blue_Galaxy": "La Galaxie Bleue",
    "Terracotta_Army": "Armée de Terre Cuite",
    "Himeji_Castle": "Château d'Himeji",
    "The_Virgo_Project": "Projet Virgo",
    "Star_Gazer": "Star Gazer",
    "Space_Carrier": "Transporteur Spatial",
    "Flying_Island": "Île Volante",
    "AI_Core": "Noyau IA",
    "Saturn_VI_Gate_CENTAURUS": "Saturne VI Porte CENTAURE",
    "Saturn_VI_Gate_HYDRA": "Saturne VI Porte HYDRE",
    "Saturn_VI_Gate_PEGASUS": "Saturne VI Porte PÉGASE",
    "Stellar_Warship": "Vaisseau de Guerre Stellaire",
    "Cosmic_Catalyst": "Catalyseur Cosmique",
}

def translate_text(text: str, *args, **kwargs) -> str:
    """Translate text to French."""
    if text in FRENCH_TRANSLATIONS:
        translated = FRENCH_TRANSLATIONS[text]
        if args or kwargs:
            try:
                if args:
                    return translated.format(*args)
                else:
                    return translated.format(**kwargs)
            except (KeyError, ValueError, IndexError):
                return translated
        return translated
    return text

def translate_gb_name(gb_name: str) -> str:
    """Translate GB name to French."""
    return GB_NAME_TRANSLATIONS.get(gb_name, gb_name)

def get_available_gb_translations() -> Dict[str, str]:
    """Get all available GB translations for manual correction."""
    return GB_NAME_TRANSLATIONS.copy()

def update_gb_translation(gb_name: str, french_name: str) -> None:
    """Update a GB translation manually."""
    GB_NAME_TRANSLATIONS[gb_name] = french_name

def add_gb_translation(gb_name: str, french_name: str) -> None:
    """Add a new GB translation."""
    GB_NAME_TRANSLATIONS[gb_name] = french_name
