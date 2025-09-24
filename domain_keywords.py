medical_keywords = [
    # Greetings and Common Phrases
    "buongiorno", "buonasera", "ciao", "salve", "buon pomeriggio", "buonanotte",
    "come stai", "come sta", "piacere", "arrivederci", "a presto", "a dopo",
    "mi chiamo", "il mio nome", "posso chiederti", "vorrei sapere",
    
    # General Lifestyle Topics
    "stile di vita", "benessere", "salute", "equilibrio", "qualità della vita", "abitudini quotidiane",
    "routine", "energia", "vitalità", "longevità", "prevenzione", "consigli pratici",
    "come posso", "quali sono", "cosa devo", "aiuto con", "suggerimenti per", "consigli per",
    "migliorare", "ottimizzare", "cambiare", "modificare", "gestire", "mantenere",

    # Question Patterns
    "come fare per", "qual è il modo migliore", "cosa consigli per", "come posso migliorare",
    "quali sono i benefici", "come gestire", "come mantenere", "cosa suggerisci per",
    "come iniziare", "quali alternative", "quali esercizi", "quali alimenti",

    # Common Phrases
    "vorrei sapere", "ho bisogno di", "mi serve aiuto", "potresti consigliarmi",
    "cerco consigli", "come dovrei", "qual è la soluzione", "come affrontare",

    # Nutrition and Healthy Eating
    "alimentazione", "nutrizione", "dieta", "pasti sani", "calorie", "cibo biologico",
    "vegetarianismo", "vegano", "proteine", "carboidrati", "grassi sani", "vitamine", "minerali", "fibre",
    "idratazione", "acqua", "bevande", "succhi", "frullati", "snack", "cibi", "cibo", "grasso",
    "idratarsi", "mangiare bene", "mangiare", "bere bene", "bere", "bere acqua", "snack sani", "pianificazione pasti", "riduzione zuccheri", "riduzione sale",
    "intolleranze alimentari", "glutine", "lattosio", "superfood", "omega-3", "antiossidanti", "fibra", "colazione", "pranzo", "cena", "pasti", "carboidrati", "snack dolci", "snack salati",
    "yogurt", "frutta", "cereali integrali", "avocado", "burro di arachidi", "noci", "mandorle", "carote", "cetrioli", "hummus",
    "proteine magre", "carboidrati complessi", "verdure", "grassi sani", "cenare", "pranzare", "colazione sana", "spuntino", "spuntino sano", "ridurre il grasso nei cibi",
    "pasti bilanciati", "dieta equilibrata", "dieta mediterranea", "dieta vegana", "dieta vegetariana",
    "dieta paleo", "dieta chetogenica", "dieta detox", "dieta a zona", "dieta low carb", "dieta", "saluta",    

    # Physical Activity and Fitness
    "esercizio fisico", "allenamento", "fitness", "palestra", "yoga", "pilates", "stretching",
    "cardio", "forza", "resistenza", "camminare", "correre", "bicicletta", "nuoto",
    "sport", "movimento", "postura", "flessibilità", "attività fisica", "attività fisica regolare", "recupero",
    "motivazione", "routine di allenamento", "obiettivi fitness", "esercizi a casa", "andare in palestra"

    # Mental Well-being
    "benessere mentale", "gestione dello stress", "mindfulness", "meditazione", "rilassamento",
    "positività", "gratitudine", "auto-miglioramento", "auto-consapevolezza", "stabilità emotiva",
    "ansia", "depressione", "burnout", "equilibrio lavoro-vita", "supporto sociale",
    "ritmi circadiani", "tempo per sé", "abitudini produttive", "focus", "concentrazione", "ridurre lo stress",
    "tecniche di rilassamento", "respirazione profonda", "visualizzazione", "yoga della risata",
    "tecniche di meditazione", "pratiche di gratitudine", "auto-compassione", "auto-cura",
    # Sleep and Rest
    "sonno", "riposo", "insonnia", "routine del sonno", "qualità del sonno", "sonno ristoratore",
    "melatonina", "dormire", "dormire bene", "orari regolari", "tecniche di rilassamento prima di dormire",

    # Healthy Habits and Prevention
    "abitudini sane", "no fumo", "no alcol", "moderazione",
    "prevenzione", "esami di routine", "check-up regolare", "igiene personale", "protezione solare",
    "igiene orale", "cura della pelle", "cura dei capelli",

    # Social and Emotional Well-being
    "relazioni", "comunicazione", "empatia", "famiglia", "amicizie", "supporto",
    "volontariato", "comunità", "attività sociali", "bilanciamento relazioni",
    "autostima", "consapevolezza di sé", "accettazione di sé",

    # Work-Life Balance and Productivity
    "equilibrio lavoro-vita", "gestione del tempo", "produttività", "routine lavorativa",
    "pausa", "detox digitale", "riduzione dello stress lavorativo", "concentrazione",
    "multitasking", "efficienza", "procrastinazione", "organizzazione",

    # Personal Development
    "obiettivi", "crescita personale", "migliorare", "apprendimento continuo", "hobby",
    "competenze", "passioni", "motivazione personale", "libri", "educazione",
    "consapevolezza finanziaria", "gestione delle finanze", "minimalismo",

    # Environmental and Sustainable Living
    "vivere sostenibile", "risparmio energetico", "plastica zero", "riciclo", "consumo consapevole",
    "riduzione degli sprechi", "mobilità sostenibile", "alimenti locali", "impatto ambientale",

    # Time for Relaxation and Recreation
    "tempo libero", "hobby", "viaggi", "esplorare", "avventura",
    "musica", "arte", "cucina", "giardinaggio", "creatività", "scrittura",

    # Additional Health & Wellness Keywords
    "medicina preventiva", "check-up", "analisi del sangue", "pressione", "frequenza cardiaca",
    "sistema immunitario", "difese immunitarie", "metabolismo", "digestione", "detox",
    "disintossicazione", "allergie", "intolleranze", "mal di schiena", "dolori muscolari",
    
    # Modern Lifestyle Concerns
    "smart working", "lavoro da casa", "ergonomia", "postura corretta", "pause attive",
    "screen time", "digital detox", "tecnologia e salute", "dispositivi elettronici",
    "blu light", "affaticamento occhi", "sindrome tunnel carpale",

    # Holistic Wellness
    "medicina olistica", "medicina naturale", "rimedi naturali", "erbe medicinali",
    "aromaterapia", "massaggio", "agopuntura", "omeopatia", "naturopatia",
    "medicina tradizionale", "terapie alternative",

    # Age-Specific Wellness
    "invecchiamento attivo", "anti-age", "menopausa", "andropausa", "terza età",
    "salute giovani", "adolescenza", "sviluppo bambini", "gravidanza", "post-parto",
    
    # Seasonal Health
    "salute invernale", "difese stagionali", "allergie primaverili", "idratazione estiva",
    "cambio stagione", "influenza stagionale", "raffreddore", "climatizzazione",

    # Beauty & Personal Care
    "cura personale", "skincare", "haircare", "igiene orale", "protezione solare",
    "cosmetici naturali", "beauty routine", "trattamenti viso", "trattamenti corpo",

    # Environmental Health
    "qualità aria", "purificazione", "inquinamento indoor", "elettrosmog", "onde elettromagnetiche",
    "materiali naturali", "prodotti eco-friendly", "sostenibilità", "ambiente domestico sano",

    # Social & Family Wellness
    "relazioni familiari", "genitori figli", "coppia", "intimità", "amicizie",
    "socializzazione", "solitudine", "isolamento", "comunicazione efficace",

    # Professional Well-being
    "soddisfazione lavoro", "carriera salute", "ambiente lavorativo", "stress professionale",
    "burnout lavorativo", "work-life balance", "produttività sana", "pause lavoro",

    # Financial Wellness
    "benessere economico", "gestione stress finanziario", "budget salute",
    "investimenti benessere", "risparmio", "spese mediche", "assicurazione sanitaria",

    # Modern Question Patterns
    "quali app per", "tecnologie per", "dispositivi per", "strumenti per",
    "come tracciare", "come monitorare", "come misurare", "come valutare",
    "quali sono i trend", "novità per", "innovazioni per", "ricerche su",
     # Weight Loss
    "perdere peso", "dimagrire", "perdita di peso", "dieta dimagrante", "bruciare grassi", "calorie bruciate"
]

def is_medical_query(query):
    """
    Check if the query contains any medical keywords in Italian.
    """
    query = query.lower()
    return any(keyword.lower() in query for keyword in medical_keywords)
