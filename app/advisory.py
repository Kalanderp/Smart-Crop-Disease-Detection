"""
Advisory Engine Module

Provides treatment recommendations, cultural management, and preventive protocols
tailored to specific diagnosed plant diseases across Sugarcane, Tomato, Corn, Wheat, Cotton, Apple, Rice, Potato.
"""

ADVISORY_KNOWLEDGE_BASE = {
    # --- Sugarcane Diseases ---
    "Sugarcane Red Rot": {
        "disease_name": "Sugarcane Red Rot",
        "urgency": "CRITICAL",
        "immediate_actions": [
            "Uproot and burn infected cane clumps immediately to prevent fungal spore dispersal in irrigation water.",
            "Drain excess water from the sugarcane field; avoid waterlogging around cane roots.",
            "Sanitize harvesting knives and machinery with 10% bleach solution."
        ],
        "treatment_recommendations": [
            "Soak setts in Carbendazim 0.1% or Thiophanate-methyl solution for 30 minutes before planting.",
            "Soil drenching around affected clumps with Trichoderma viride bio-fungicide (5 kg/ha mixed with FYM).",
            "Foliar application of Copper Oxychloride (0.3%) at early lesion appearance."
        ],
        "preventive_measures": [
            "Plant certified Red Rot resistant varieties (e.g., Co 86032, Co 0238 certified disease-free, CoV 92102).",
            "Perform Moist Hot Air Treatment (MHAT) of seed setts at 54°C for 2.5 hours.",
            "Practice 2-year crop rotation with paddy or green manure crops (Crotalaria juncea)."
        ]
    },
    "Sugarcane Orange Rust": {
        "disease_name": "Sugarcane Orange Rust",
        "urgency": "High",
        "immediate_actions": [
            "Inspect upper leaves for orange-brown pustule density.",
            "Refrain from high nitrogen top-dressing; maintain balanced K fertilizer."
        ],
        "treatment_recommendations": [
            "Foliar spray of Pyraclostrobin + Fluxapyroxad or Azoxystrobin at early pustule onset.",
            "Apply Propiconazole 25% EC (1 ml/L water) every 14 days during humid periods."
        ],
        "preventive_measures": [
            "Grow rust-resistant sugarcane cultivars.",
            "Avoid dense ratoon cropping in high-humidity lowlands."
        ]
    },
    "Sugarcane Smut": {
        "disease_name": "Sugarcane Smut",
        "urgency": "CRITICAL",
        "immediate_actions": [
            "Cover black whip-like shoots with cloth bags before cutting and burning to contain teliospores.",
            "Rogue infected stool roots completely."
        ],
        "treatment_recommendations": [
            "Sett treatment with Triadimefon 25% WP (1 g/L) prior to planting.",
            "Foliar application of Tebuconazole fungicide."
        ],
        "preventive_measures": [
            "Use smut-free seed nursery setts.",
            "Avoid taking ratoons from smut-affected fields."
        ]
    },
    "Sugarcane Yellow Leaf Virus": {
        "disease_name": "Sugarcane Yellow Leaf Virus",
        "urgency": "Medium-High",
        "immediate_actions": [
            "Deploy sticky yellow traps to monitor vector Sugarcane Aphids (Melanaphis sacchari).",
            "Uproot severely chlorotic stunt plants."
        ],
        "treatment_recommendations": [
            "Control aphid vectors with Imidacloprid 17.8% SL or Thiamethoxam foliar spray.",
            "Apply foliar micronutrient spray (Zinc Sulfate + Ferrous Sulfate) to alleviate yellowing stress."
        ],
        "preventive_measures": [
            "Use tissue-culture derived disease-free plantlets.",
            "Keep field borders clear of host weed grasses."
        ]
    },
    "Sugarcane Brown Spot": {
        "disease_name": "Sugarcane Brown Spot",
        "urgency": "Medium",
        "immediate_actions": [
            "Prune severely spotted lower leaves to improve canopy aeration."
        ],
        "treatment_recommendations": [
            "Foliar application of Mancozeb 75% WP (2.5 g/L water) or Copper Hydroxide."
        ],
        "preventive_measures": [
            "Maintain optimal field drainage and proper plant row spacing (1.2m to 1.5m)."
        ]
    },
    "Healthy Sugarcane Crop": {
        "disease_name": "Healthy Sugarcane Crop",
        "urgency": "Low (Maintenance)",
        "immediate_actions": [
            "Maintain regular earthing-up and trash mulching for soil moisture conservation."
        ],
        "treatment_recommendations": [
            "No chemical fungicides required.",
            "Apply Azospirillum and Phosphobacteria bio-fertilizers."
        ],
        "preventive_measures": [
            "Monitor trash cover and maintain soil moisture between 45-60%."
        ]
    },

    # --- Tomato Diseases ---
    "Tomato Early Blight": {
        "disease_name": "Tomato Early Blight",
        "urgency": "Medium-High",
        "immediate_actions": [
            "Prune and safely destroy lower infected leaves (do not compost infected foliage).",
            "Avoid overhead sprinkler irrigation to keep leaf canopy dry.",
            "Mulch soil around plant base with clean straw or plastic to prevent spore splash-back."
        ],
        "treatment_recommendations": [
            "Apply copper-based organic fungicide or Chlorothalonil every 7-10 days.",
            "Utilize bio-fungicide containing Bacillus subtilis as a preventative spray.",
            "Ensure wide plant spacing (at least 60 cm apart) to maximize air circulation."
        ],
        "preventive_measures": [
            "Implement 3-4 year crop rotation away from Solanaceous species.",
            "Use disease-resistant certified hybrid seed varieties.",
            "Perform post-harvest soil solarization and deep tillage."
        ]
    },
    "Tomato Late Blight": {
        "disease_name": "Tomato Late Blight",
        "urgency": "CRITICAL",
        "immediate_actions": [
            "Isolate affected farm plot immediately; rogue severely infected plants.",
            "Halt overhead watering and reduce humidity around crop rows."
        ],
        "treatment_recommendations": [
            "Apply systemic fungicides containing Mancozeb, Metalaxyl, or Cymoxanil immediately."
        ],
        "preventive_measures": [
            "Plant resistant crop cultivars and destroy potato storage volunteer shoots."
        ]
    },
    "Tomato Yellow Leaf Curl Virus": {
        "disease_name": "Tomato Yellow Leaf Curl Virus",
        "urgency": "High",
        "immediate_actions": [
            "Deploy yellow sticky traps to capture vector Whiteflies.",
            "Uproot and destroy stunted virus-infected plants."
        ],
        "treatment_recommendations": [
            "Apply neem oil (1-2%) or insecticidal soaps for organic whitefly control."
        ],
        "preventive_measures": [
            "Plant TYLCV-resistant hybrids and use 50-mesh insect netting."
        ]
    },
    "Healthy Tomato Crop": {
        "disease_name": "Healthy Tomato Crop",
        "urgency": "Low (Maintenance)",
        "immediate_actions": ["Maintain balanced N-P-K nutrient feeding and drip irrigation."],
        "treatment_recommendations": ["No curative treatments required."],
        "preventive_measures": ["Keep perimeter free of invasive weeds."]
    },

    # --- Corn Diseases ---
    "Corn Common Rust": {
        "disease_name": "Corn Common Rust",
        "urgency": "Medium",
        "immediate_actions": ["Monitor pustule density per leaf."],
        "treatment_recommendations": ["Apply triazole or strobilurin-based foliar fungicides."],
        "preventive_measures": ["Select rust-resistant corn hybrids."]
    },
    "Corn Northern Leaf Blight": {
        "disease_name": "Corn Northern Leaf Blight",
        "urgency": "High",
        "immediate_actions": ["Destroy heavily blighted crop residues post-harvest."],
        "treatment_recommendations": ["Foliar spray of Azoxystrobin + Propiconazole."],
        "preventive_measures": ["Rotate crop with non-grasses."]
    },

    # --- Wheat Diseases ---
    "Wheat Leaf Rust": {
        "disease_name": "Wheat Leaf Rust",
        "urgency": "High",
        "immediate_actions": ["Inspect flag leaves immediately."],
        "treatment_recommendations": ["Foliar application of Tebuconazole."],
        "preventive_measures": ["Sow certified rust-resistant wheat varieties."]
    },

    # --- Cotton Diseases ---
    "Cotton Bacterial Blight": {
        "disease_name": "Cotton Bacterial Blight",
        "urgency": "High",
        "immediate_actions": ["Refrain from field operations when foliage is wet."],
        "treatment_recommendations": ["Foliar spray of Streptomycin sulfate + Copper oxychloride."],
        "preventive_measures": ["Use acid-delinted seeds."]
    },

    # --- Apple Diseases ---
    "Apple Scab": {
        "disease_name": "Apple Scab",
        "urgency": "Medium",
        "immediate_actions": ["Rake and burn fallen orchard leaves in autumn."],
        "treatment_recommendations": ["Apply Captan or Myclobutanil fungicides."],
        "preventive_measures": ["Plant scab-resistant apple cultivars."]
    },

    # --- Rice Diseases ---
    "Rice Leaf Blast": {
        "disease_name": "Rice Leaf Blast",
        "urgency": "CRITICAL",
        "immediate_actions": ["Drain flooded rice paddies temporarily."],
        "treatment_recommendations": ["Apply Tricyclazole 75% WP at onset of lesions."],
        "preventive_measures": ["Plant blast-resistant paddy varieties."]
    },

    # --- Potato Diseases ---
    "Potato Late Blight": {
        "disease_name": "Potato Late Blight",
        "urgency": "CRITICAL",
        "immediate_actions": ["Apply systemic protective fungicides immediately."],
        "treatment_recommendations": ["Spray Mancozeb + Cymoxanil."],
        "preventive_measures": ["Use certified disease-free seed tubers."]
    }
}

def get_advisory(disease_name: str) -> dict:
    """
    Retrieves treatment advisory recommendations based on diagnosed disease.
    """
    return ADVISORY_KNOWLEDGE_BASE.get(
        disease_name, 
        ADVISORY_KNOWLEDGE_BASE.get("Sugarcane Red Rot", ADVISORY_KNOWLEDGE_BASE["Tomato Early Blight"])
    )
