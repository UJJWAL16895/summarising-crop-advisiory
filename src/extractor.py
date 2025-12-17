import re

class EntityExtractor:
    def __init__(self):
        # A simple but effective dictionary of common agro-chemicals and crops
        # In a real final year project, this could be loaded from a CSV/Database or Spacy model
        self.chemicals = [
            "Propiconazole", "Mancozeb", "Dimethoate", "Urea", "DAP", "Glyphosate",
            "Chlorpyrifos", "Cypermethrin", "Imidacloprid", "Carbendazim", 
            "Clodinafop", "Oxydemeton Methyl", "Sulfur", "Zinc Sulfate"
        ]
        
        self.crops = [
            "Wheat", "Rice", "Maize", "Cotton", "Sugarcane", "Mustard", "Potato", "Tomato"
        ]

    def extract_entities(self, text):
        found_chemicals = set()
        found_crops = set()
        
        # Case insensitive search
        text_lower = text.lower()
        
        for chem in self.chemicals:
            if chem.lower() in text_lower:
                found_chemicals.add(chem)
                
        for crop in self.crops:
            if crop.lower() in text_lower:
                found_crops.add(crop)
                
        return {
            "chemicals": list(found_chemicals),
            "crops": list(found_crops)
        }

# Singleton
_extractor_instance = None

def get_extractor():
    global _extractor_instance
    if _extractor_instance is None:
        _extractor_instance = EntityExtractor()
    return _extractor_instance
