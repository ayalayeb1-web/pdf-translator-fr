"""German course for Senri: immigration first, then pharmacy German for the Approbation.
A1–B1 (written): daily life, offices, work — B1 is the DTZ level for settlement and citizenship.
B2 (written): "Fachsprache Pharmazie" — counselling, dosage, leaflets, interactions, talking to doctors.
C1–C2: syllabus (C1 = Fachsprachprüfung for pharmacists). Writes assets/content/de.json.
Run: python3 tools/german_course.py
"""
import json
import os

from german_words import add_words, check_words
from italian_course import UNIT_COLORS, check, grammar, reading, vocab


def text(lid, title, body, translation, questions, listening=False):
    """A text without word-by-word glosses; heard instead of read when listening."""
    return reading(lid, title, [(w, "") for w in body.split()], translation, questions) | ({"listening": True} if listening else {})


def writing(lid, title, point, explain, examples, answers, orders=()):
    l = grammar(lid, title, point, explain, examples, [], list(orders))
    l["exercises"] += [{"write": a, "en": q} for q, a in answers]
    return l


A1 = [
    # for absolute beginners: no "order" exercise here, nothing assumes prior German
    {"title": "Ganz von vorn", "icon": "🌱", "lessons": [
        grammar("de-a0-laute", "Reading German aloud", "ei · ie · eu · au · z · w",
                "Good news: German is read almost exactly as it is written. Learn a few letter groups and you can read any word. "
                "ei sounds like English \"eye\", ie like \"ee\", eu like \"oy\", au like \"ow\". z is always \"ts\", w is \"v\". "
                "Listen to each example, then repeat it aloud.",
                [("drei", "three (ei = eye)"), ("vier", "four (ie = ee)"), ("heute", "today (eu = oy)"), ("Haus", "house (au = ow)"),
                 ("zwei", "two (z = ts, w = v)"), ("Wasser", "water (w = v)")],
                [("dr＿", ["ei", "ie", "eu", "au"], "ei", "three"), ("v＿r", ["ie", "ei", "eu", "au"], "ie", "four"),
                 ("h＿te", ["eu", "ei", "ie", "au"], "eu", "today"), ("H＿s", ["au", "eu", "ie", "ei"], "au", "house"),
                 ("＿wei", ["z", "s", "c", "t"], "z", "two"), ("＿asser", ["W", "V", "F", "B"], "W", "water")], []),
        grammar("de-a0-umlaut", "The special letters", "ä · ö · ü · ß · ch · sch",
                "ü is the French u in \"rue\", ö is the French eu in \"peu\", ä is close to è. ß is simply a sharp ss. "
                "sch sounds like English \"sh\". ch after i or e is a soft hiss (ich); after a, o, u it is rough, in the throat (Buch).",
                [("Tür", "door"), ("schön", "beautiful"), ("Mädchen", "girl"), ("Straße", "street"), ("ich", "I"), ("Schule", "school"), ("Buch", "book")],
                [("T＿r", ["ü", "u", "ö", "o"], "ü", "door"), ("sch＿n", ["ö", "o", "ü", "ä"], "ö", "beautiful"),
                 ("M＿dchen", ["ä", "ö", "ü", "a"], "ä", "girl"), ("Stra＿e", ["ß", "b", "z", "ch"], "ß", "street"),
                 ("i＿", ["ch", "sch", "g", "k"], "ch", "I"), ("＿ule", ["Sch", "Ch", "St", "Sp"], "Sch", "school")], []),
        vocab("de-a0-bekannt", "Words you already know", [
            ("die Apotheke", "pharmacy"), ("das Medikament", "medicine"), ("die Tablette", "tablet"), ("die Allergie", "allergy"),
            ("der Patient", "patient"), ("das Vitamin", "vitamin"), ("der Kaffee", "coffee"), ("das Hotel", "hotel"),
        ]),
        vocab("de-a0-hilfe", "Survival phrases", [
            ("Ich verstehe nicht.", "I don't understand."), ("Langsam, bitte.", "Slowly, please."), ("Noch einmal, bitte.", "Once more, please."),
            ("Was bedeutet das?", "What does that mean?"), ("Ich lerne Deutsch.", "I'm learning German."), ("Ich weiß nicht.", "I don't know."),
            ("Sprechen Sie Englisch?", "Do you speak English?"), ("Hilfe!", "Help!"),
        ]),
        grammar("de-a0-pronomen", "I, you, he, she", "ich · du · er · sie · es · wir · ihr · Sie",
                "These little words say who is acting: ich (I), du (you, to a friend or child), er (he), sie (she), es (it), wir (we), ihr (you all). "
                "Sie with a capital S is the polite \"you\", like French vous: use it with every patient. The verb ending changes with the person; for now just recognise it.",
                [("ich lerne", "I learn"), ("du lernst", "you learn (friend)"), ("er lernt", "he learns"), ("wir lernen", "we learn"), ("Sie lernen", "you learn (polite)")],
                [("＿ lerne Deutsch.", ["Ich", "Du", "Er", "Wir"], "Ich", "I'm learning German."),
                 ("＿ lernst Deutsch.", ["Du", "Ich", "Er", "Wir"], "Du", "You're learning German. (to a friend)"),
                 ("＿ lernen Deutsch.", ["Wir", "Ich", "Du", "Er"], "Wir", "We're learning German."),
                 ("Lernen ＿ Deutsch?", ["Sie", "ich", "du", "er"], "Sie", "Are you learning German? (polite)")], []),
    ]},
    {"title": "Hallo!", "icon": "👋", "lessons": [
        vocab("de-a1-gruss", "Greetings", [
            ("hallo", "hello"), ("guten Morgen", "good morning"), ("guten Tag", "hello (formal)"), ("guten Abend", "good evening"),
            ("tschüss", "bye (informal)"), ("auf Wiedersehen", "goodbye (formal)"), ("danke", "thank you"), ("bitte", "please / you're welcome"),
            ("Entschuldigung", "excuse me / sorry"),
        ]),
        grammar("de-a1-sein", "I am…", "sein: ich bin, du bist, er/sie ist, Sie sind",
                "Sein means \"to be\": ich bin, du bist (informal you), er / sie / es ist, Sie sind (formal you). "
                "In offices, at work and with patients always use Sie (capital S): \"Sind Sie Frau Weber?\".",
                [("Ich bin Amina.", "I'm Amina."), ("Bist du neu hier?", "Are you new here?"), ("Sind Sie Herr Klein?", "Are you Mr Klein?")],
                [("Ich ＿ Karim.", ["bin", "bist", "ist", "sind"], "bin", "I'm Karim."),
                 ("Du ＿ aus Syrien.", ["bist", "bin", "ist", "sind"], "bist", "You're from Syria."),
                 ("＿ Sie Frau Schmidt?", ["Sind", "Bist", "Ist", "Bin"], "Sind", "Are you Mrs Schmidt?"),
                 ("Er ＿ Apotheker.", ["ist", "bin", "bist", "sind"], "ist", "He's a pharmacist.")],
                [("Ich|bin|Apothekerin", "I'm a pharmacist (f)."), ("Sind|Sie|Frau|Weber?", "Are you Mrs Weber?")]),
        grammar("de-a1-praesens", "Name, country, home", "heißen · kommen aus · wohnen in",
                "Regular verbs drop -en and add -e, -st, -t: ich wohne, du wohnst, er wohnt, Sie wohnen. "
                "Kommen aus + country (ich komme aus Tunesien), wohnen in + city (ich wohne in Köln).",
                [("Ich heiße Omar.", "My name is Omar."), ("Woher kommen Sie?", "Where are you from?"), ("Ich wohne in Berlin.", "I live in Berlin.")],
                [("Ich ＿ Lina.", ["heiße", "heißt", "heißen", "heiß"], "heiße", "My name is Lina."),
                 ("Woher ＿ du?", ["kommst", "komme", "kommt", "kommen"], "kommst", "Where are you from?"),
                 ("Wir wohnen ＿ Hamburg.", ["in", "aus", "nach", "an"], "in", "We live in Hamburg."),
                 ("Ich komme ＿ Algerien.", ["aus", "in", "von", "nach"], "aus", "I come from Algeria.")],
                [("Ich|wohne|seit|zwei|Jahren|in|Deutschland", "I've been living in Germany for two years.")]),
        vocab("de-a1-laender", "Countries & languages", [
            ("Deutschland", "Germany"), ("Frankreich", "France"), ("die Türkei", "Turkey"), ("Syrien", "Syria"),
            ("Deutsch", "German (language)"), ("Französisch", "French (language)"), ("Arabisch", "Arabic"), ("Englisch", "English"),
        ]),
        reading("de-a1-r-amina", "Reading: Amina introduces herself", [
            ("Guten", "good"), ("Tag!", "day"), ("Ich", "I"), ("heiße", "am called"), ("Amina.", "Amina"), ("Ich", "I"),
            ("komme", "come"), ("aus", "from"), ("Tunesien", "Tunisia"), ("und", "and"), ("wohne", "live"), ("seit", "for / since"),
            ("einem", "one"), ("Jahr", "year"), ("in", "in"), ("Leipzig.", "Leipzig"), ("Ich", "I"), ("bin", "am"),
            ("Apothekerin.", "a pharmacist"), ("Jetzt", "now"), ("lerne", "learn"), ("ich", "I"), ("Deutsch", "German"),
            ("im", "in the"), ("Integrationskurs.", "integration course"),
        ], "Hello! My name is Amina. I come from Tunisia and have been living in Leipzig for a year. I'm a pharmacist. Now I'm learning German in the integration course.",
            [("Where is Amina from?", ["Tunisia", "Germany", "France", "Morocco"], "Tunisia"),
             ("What is her profession?", ["Pharmacist", "Doctor", "Teacher", "Nurse"], "Pharmacist"),
             ("Where does she learn German?", ["In the integration course", "At university", "At work", "Online"], "In the integration course")]),
        grammar("de-a1-janein", "Yes/no questions", "Kommen Sie aus …? · Ja. / Nein. / Doch.",
                "To ask a yes/no question, put the verb first: \"Sie wohnen hier.\" becomes \"Wohnen Sie hier?\". Your voice goes up at the end. "
                "Answer with ja or nein. If the question contains a \"not\" and you disagree, say doch, exactly like French \"si\".",
                [("Sprechen Sie Deutsch?", "Do you speak German?"), ("Ja, ein bisschen.", "Yes, a little."), ("Sind Sie Apothekerin?", "Are you a pharmacist?"),
                 ("Kommst du nicht? – Doch!", "Aren't you coming? – Yes, I am!")],
                [("＿ Sie in Berlin?", ["Wohnen", "Wohne", "Wohnst", "Wohnt"], "Wohnen", "Do you live in Berlin? (polite)"),
                 ("＿ du Kaffee?", ["Trinkst", "Trinken", "Trinke", "Trinkt"], "Trinkst", "Do you drink coffee? (friend)"),
                 ("Sind Sie nicht müde? – ＿, sehr!", ["Doch", "Nein", "Nicht", "Kein"], "Doch", "Aren't you tired? – Yes, very!")],
                [("Sprechen|Sie|Englisch?", "Do you speak English?"), ("Haben|Sie|heute|Zeit?", "Do you have time today?")]),
    ]},
    {"title": "Zahlen & Zeit", "icon": "🕐", "lessons": [
        vocab("de-a1-zahl1", "Numbers 1–10", [
            ("eins", "one"), ("zwei", "two"), ("drei", "three"), ("vier", "four"), ("fünf", "five"),
            ("sechs", "six"), ("sieben", "seven"), ("acht", "eight"), ("neun", "nine"), ("zehn", "ten"),
        ]),
        vocab("de-a1-zahl2", "Numbers 11–20", [
            ("elf", "eleven"), ("zwölf", "twelve"), ("dreizehn", "thirteen"), ("vierzehn", "fourteen"), ("fünfzehn", "fifteen"),
            ("sechzehn", "sixteen"), ("siebzehn", "seventeen"), ("achtzehn", "eighteen"), ("neunzehn", "nineteen"), ("zwanzig", "twenty"),
        ]),
        grammar("de-a1-uhr", "What time is it?", "Wie spät ist es? · Es ist drei Uhr · halb vier",
                "Es ist + number + Uhr: \"Es ist acht Uhr\". Careful: halb vier means half past THREE (half-way to four). "
                "Viertel nach drei = 3:15, Viertel vor vier = 3:45. Appointments use um: \"Ihr Termin ist um 9 Uhr\".",
                [("Wie spät ist es?", "What time is it?"), ("Es ist halb neun.", "It's half past eight."), ("Der Termin ist um zehn Uhr.", "The appointment is at ten.")],
                [("Es ist acht ＿.", ["Uhr", "Stunde", "Zeit", "Minute"], "Uhr", "It's eight o'clock."),
                 ("Der Kurs beginnt ＿ neun Uhr.", ["um", "am", "im", "in"], "um", "The course starts at nine."),
                 ("7:30 = Es ist halb ＿.", ["acht", "sieben", "neun", "sechs"], "acht", "It's half past seven.")],
                [("Mein|Termin|ist|um|zehn|Uhr", "My appointment is at ten o'clock.")]),
        vocab("de-a1-tage", "Days of the week", [
            ("Montag", "Monday"), ("Dienstag", "Tuesday"), ("Mittwoch", "Wednesday"), ("Donnerstag", "Thursday"),
            ("Freitag", "Friday"), ("Samstag", "Saturday"), ("Sonntag", "Sunday"), ("heute", "today"), ("morgen", "tomorrow"),
        ]),
        vocab("de-a1-zahl3", "Numbers 20–100", [
            ("einundzwanzig", "21"), ("dreißig", "30"), ("vierzig", "40"), ("fünfzig", "50"), ("sechzig", "60"),
            ("siebzig", "70"), ("achtzig", "80"), ("neunzig", "90"), ("hundert", "100"),
        ]),
        grammar("de-a1-zahlen-lesen", "Reading big numbers", "24 = vier·und·zwanzig",
                "From 21 on, German says the units first: 24 is \"four-and-twenty\". Write it as one word. This matters in a pharmacy: "
                "52 (zweiundfünfzig) and 25 (fünfundzwanzig) are easy to mix up. Prices: 3,50 € is \"drei Euro fünfzig\".",
                [("vierundzwanzig", "24"), ("fünfunddreißig", "35"), ("achtundsechzig", "68"), ("drei Euro fünfzig", "€3.50"), ("hundert Milligramm", "100 milligrams")],
                [("25 = ＿", ["fünfundzwanzig", "zweiundfünfzig", "fünfzehn", "fünfzig"], "fünfundzwanzig", "twenty-five"),
                 ("43 = ＿", ["dreiundvierzig", "vierunddreißig", "dreizehn", "vierzig"], "dreiundvierzig", "forty-three"),
                 ("76 = ＿", ["sechsundsiebzig", "siebenundsechzig", "sechzehn", "siebzig"], "sechsundsiebzig", "seventy-six"),
                 ("2,80 € = zwei Euro ＿", ["achtzig", "achtzehn", "acht", "achtundzwanzig"], "achtzig", "€2.80")], []),
    ]},
    {"title": "Formulare", "icon": "📝", "lessons": [
        vocab("de-a1-formular", "Personal data (forms)", [
            ("der Name", "surname"), ("der Vorname", "first name"), ("das Geburtsdatum", "date of birth"), ("der Geburtsort", "place of birth"),
            ("die Adresse", "address"), ("die Postleitzahl", "postcode"), ("die Staatsangehörigkeit", "nationality"),
            ("der Familienstand", "marital status"), ("ledig", "single"), ("verheiratet", "married"), ("die Unterschrift", "signature"),
        ]),
        grammar("de-a1-wfragen", "Questions at the office", "W-Fragen: Wie? Wo? Woher? Wann? Was?",
                "Question words come first, the verb second: \"Wie ist Ihr Name?\", \"Wo wohnen Sie?\", \"Wann sind Sie geboren?\". "
                "Yes/no questions start with the verb: \"Sind Sie verheiratet?\".",
                [("Wie ist Ihr Name?", "What is your name?"), ("Wann sind Sie geboren?", "When were you born?"), ("Was sind Sie von Beruf?", "What is your job?")],
                [("＿ ist Ihre Adresse?", ["Wie", "Wo", "Wer", "Wann"], "Wie", "What is your address?"),
                 ("＿ kommen Sie?", ["Woher", "Wo", "Wie", "Was"], "Woher", "Where do you come from?"),
                 ("＿ sind Sie geboren?", ["Wann", "Wer", "Was", "Woher"], "Wann", "When were you born?"),
                 ("＿ sind Sie von Beruf?", ["Was", "Wie", "Wer", "Wo"], "Was", "What do you do for a living?")],
                [("Wie|ist|Ihre|Telefonnummer?", "What is your phone number?")]),
        grammar("de-a1-artikel", "der, die, das", "der / die / das · ein / eine",
                "German nouns have three genders: der (masculine), die (feminine), das (neuter). Learn each noun WITH its article. "
                "Indefinite: ein (der, das), eine (die). Plural is always die. Nouns are written with a capital letter.",
                [("der Pass", "the passport"), ("die Apotheke", "the pharmacy"), ("das Rezept", "the prescription"), ("Ich brauche ein Formular.", "I need a form.")],
                [("＿ Apotheke ist geschlossen.", ["Die", "Der", "Das", "Den"], "Die", "The pharmacy is closed."),
                 ("＿ Rezept ist hier.", ["Das", "Der", "Die", "Den"], "Das", "The prescription is here."),
                 ("Das ist ＿ Termin.", ["ein", "eine", "einen", "einer"], "ein", "That is an appointment."),
                 ("Ich habe ＿ Frage.", ["eine", "ein", "einen", "der"], "eine", "I have a question.")],
                [("Hier|ist|das|Formular", "Here is the form.")]),
        reading("de-a1-r-anmeldung", "Reading: the registration form", [
            ("Name:", "surname"), ("Haddad.", "Haddad"), ("Vorname:", "first name"), ("Karim.", "Karim"), ("Geburtsdatum:", "date of birth"),
            ("12.", "12th"), ("März", "March"), ("1994.", "1994"), ("Geburtsort:", "place of birth"), ("Damaskus.", "Damascus"),
            ("Staatsangehörigkeit:", "nationality"), ("syrisch.", "Syrian"), ("Familienstand:", "marital status"), ("verheiratet,", "married"),
            ("zwei", "two"), ("Kinder.", "children"), ("Neue", "new"), ("Adresse:", "address"), ("Gartenstraße", "Gartenstraße"),
            ("5,", "5"), ("50667", "50667"), ("Köln.", "Cologne"),
        ], "Surname: Haddad. First name: Karim. Date of birth: 12 March 1994. Place of birth: Damascus. Nationality: Syrian. Marital status: married, two children. New address: Gartenstraße 5, 50667 Cologne.",
            [("What is Karim's surname?", ["Haddad", "Karim", "Köln", "Damaskus"], "Haddad"),
             ("Is he married?", ["Yes, with two children", "No, single", "Divorced", "Not stated"], "Yes, with two children"),
             ("In which city is his new address?", ["Cologne", "Damascus", "Berlin", "Bonn"], "Cologne")]),
        grammar("de-a1-buchstabieren", "Spelling your name", "Wie schreibt man das? · A wie Anton",
                "You will spell your name on the phone and at every office, and in the exam. Tricky letters: E = \"eh\", I = \"ee\", "
                "G = \"geh\", J = \"yot\", V = \"fow\", W = \"veh\", Y = \"ypsilon\", Z = \"tset\". Use a word to be clear: \"B wie Berta\". "
                "Double letters: \"Doppel-L\".",
                [("Können Sie das bitte buchstabieren?", "Can you spell that, please?"), ("Wie schreibt man das?", "How do you write that?"),
                 ("H – A – D – D – A – D", "H-A-D-D-A-D"), ("B wie Berta", "B as in Berta"), ("mit Doppel-L", "with double L")],
                [("Können Sie das bitte ＿?", ["buchstabieren", "bezahlen", "wohnen", "heißen"], "buchstabieren", "Can you spell that, please?"),
                 ("Wie ＿ man das?", ["schreibt", "schreiben", "schreibst", "schreibe"], "schreibt", "How do you write that?"),
                 ("B ＿ Berta", ["wie", "wo", "wer", "was"], "wie", "B as in Berta")],
                [("Wie|ist|Ihr|Familienname?", "What is your surname?")]),
    ]},
    {"title": "Familie & Wohnung", "icon": "🏠", "lessons": [
        vocab("de-a1-familie", "Family", [
            ("die Mutter", "mother"), ("der Vater", "father"), ("die Eltern", "parents"), ("der Bruder", "brother"),
            ("die Schwester", "sister"), ("der Sohn", "son"), ("die Tochter", "daughter"), ("die Kinder", "children"),
        ]),
        grammar("de-a1-haben", "I have…", "haben: ich habe, du hast, er hat, wir haben, Sie haben",
                "Haben means \"to have\": ich habe, du hast, er / sie hat, wir haben, ihr habt, sie / Sie haben. "
                "Haben + kein / keine for \"no\": \"Ich habe keine Kinder\", \"Ich habe keinen Termin\".",
                [("Ich habe zwei Kinder.", "I have two children."), ("Haben Sie ein Rezept?", "Do you have a prescription?"), ("Er hat keine Zeit.", "He has no time.")],
                [("Ich ＿ eine Tochter.", ["habe", "hast", "hat", "haben"], "habe", "I have a daughter."),
                 ("＿ Sie ein Rezept?", ["Haben", "Hast", "Hat", "Habe"], "Haben", "Do you have a prescription?"),
                 ("Sie ＿ keine Zeit.", ["hat", "habe", "hast", "haben"], "hat", "She has no time."),
                 ("Wir haben ＿ Auto.", ["kein", "keine", "nicht", "keinen"], "kein", "We don't have a car.")],
                [("Ich|habe|drei|Geschwister", "I have three siblings.")]),
        vocab("de-a1-wohnung", "The flat", [
            ("die Wohnung", "flat / apartment"), ("das Zimmer", "room"), ("die Küche", "kitchen"), ("das Bad", "bathroom"),
            ("die Miete", "rent"), ("die Nebenkosten", "utility costs"), ("der Vermieter", "landlord"), ("der Mietvertrag", "rental contract"),
        ]),
        grammar("de-a1-possessiv", "My, your, his, her", "mein · dein · sein · ihr · Ihr",
                "mein = my, dein = your (friend), sein = his, ihr = her, Ihr with a capital = your (polite). Add -e before feminine and plural nouns: "
                "mein Bruder, but meine Schwester, meine Kinder.",
                [("Das ist mein Mann.", "This is my husband."), ("Meine Schwester wohnt in Algier.", "My sister lives in Algiers."),
                 ("Wie ist Ihre Adresse?", "What is your address?"), ("Sein Sohn ist acht Jahre alt.", "His son is eight years old.")],
                [("Das ist ＿ Mutter.", ["meine", "mein", "meinen", "ich"], "meine", "This is my mother."),
                 ("Wie ist ＿ Name? (formal)", ["Ihr", "Ihre", "Sie", "Ihren"], "Ihr", "What is your name? (polite)"),
                 ("Paul und ＿ Frau kommen.", ["seine", "sein", "ihr", "dein"], "seine", "Paul and his wife are coming.")],
                [("Meine|Kinder|lernen|auch|Deutsch.", "My children are learning German too.")]),
    ]},
    {"title": "Einkaufen", "icon": "🛒", "lessons": [
        vocab("de-a1-essen", "Food & shopping", [
            ("das Brot", "bread"), ("die Milch", "milk"), ("das Obst", "fruit"), ("das Gemüse", "vegetables"),
            ("das Fleisch", "meat"), ("der Käse", "cheese"), ("die Kasse", "checkout"), ("der Kassenbon", "receipt"),
        ]),
        grammar("de-a1-moechten", "I'd like…", "Ich möchte… · Ich hätte gern…",
                "Ich möchte (I would like) + noun or verb: \"Ich möchte zwei Brötchen\". Ich hätte gern is just as polite in shops. "
                "Ask the price with \"Was kostet das?\".",
                [("Ich möchte ein Brot, bitte.", "I'd like a loaf of bread, please."), ("Ich hätte gern 200 Gramm Käse.", "I'd like 200 grams of cheese."), ("Was kostet das?", "How much is that?")],
                [("Ich ＿ zwei Brötchen, bitte.", ["möchte", "möchtest", "möchten", "mag"], "möchte", "I'd like two bread rolls, please."),
                 ("Ich hätte ＿ ein Kilo Äpfel.", ["gern", "gut", "viel", "lieb"], "gern", "I'd like a kilo of apples."),
                 ("Was ＿ die Milch?", ["kostet", "kosten", "kostest", "koste"], "kostet", "How much is the milk?")],
                [("Ich|möchte|mit|Karte|bezahlen", "I'd like to pay by card.")]),
        grammar("de-a1-akkusativ", "The object: einen, eine, ein", "Akkusativ: der → den / einen",
                "The direct object takes the accusative. Only the masculine changes: der → den, ein → einen. "
                "\"Ich kaufe einen Apfel\", \"Ich brauche den Pass\". Feminine and neuter stay the same: eine Tablette, ein Rezept.",
                [("Ich kaufe einen Apfel.", "I'm buying an apple."), ("Haben Sie einen Termin?", "Do you have an appointment?"), ("Ich suche den Ausgang.", "I'm looking for the exit.")],
                [("Ich brauche ＿ Termin.", ["einen", "ein", "eine", "einem"], "einen", "I need an appointment."),
                 ("Ich kaufe ＿ Brot.", ["ein", "einen", "eine", "einer"], "ein", "I'm buying a loaf of bread."),
                 ("Haben Sie ＿ Stift?", ["einen", "ein", "eine", "der"], "einen", "Do you have a pen?")],
                [("Ich|suche|einen|Supermarkt", "I'm looking for a supermarket.")]),
        grammar("de-a1-negation", "Saying no: nicht, kein", "kein + noun · nicht + everything else",
                "Use kein instead of ein or no article: \"Ich habe keine Zeit\". Use nicht for verbs, adjectives and names: \"Ich komme nicht\", \"Das ist nicht teuer\". "
                "kein takes the same endings as ein: kein Brot, keine Milch, keinen Käse.",
                [("Ich habe keine Allergie.", "I have no allergy."), ("Ich esse kein Fleisch.", "I don't eat meat."),
                 ("Das ist nicht teuer.", "That's not expensive."), ("Ich verstehe das nicht.", "I don't understand that.")],
                [("Ich habe ＿ Zeit.", ["keine", "nicht", "kein", "nein"], "keine", "I have no time."),
                 ("Ich komme heute ＿.", ["nicht", "kein", "keine", "nein"], "nicht", "I'm not coming today."),
                 ("Wir haben ＿ Brot.", ["kein", "nicht", "keine", "keinen"], "kein", "We have no bread."),
                 ("Ich möchte ＿ Kaffee.", ["keinen", "nicht", "keine", "nein"], "keinen", "I don't want any coffee.")],
                [("Das|ist|nicht|meine|Tasche.", "That's not my bag.")]),
        text("de-a1-h-markt", "Listening: at the market",
             "Guten Tag! Ich möchte bitte ein Kilo Tomaten und sechs Eier. – Gern. Noch etwas? – Ja, ein Brot, bitte. Was kostet das? – Das macht acht Euro vierzig.",
             "Hello! I'd like a kilo of tomatoes and six eggs, please. – Sure. Anything else? – Yes, a loaf of bread, please. How much is it? – That's eight euros forty.",
             [("How many eggs does the customer want?", ["6", "7", "16", "1"], "6"), ("What else does the customer buy?", ["Bread", "Milk", "Cheese", "Meat"], "Bread"),
              ("How much is it?", ["€8.40", "€4.80", "€8.14", "€18.40"], "€8.40")], listening=True),
    ]},
    {"title": "Der Alltag", "icon": "☀️", "lessons": [
        vocab("de-a1-verben", "Everyday verbs", [
            ("arbeiten", "to work"), ("lernen", "to learn"), ("schlafen", "to sleep"), ("essen", "to eat"),
            ("fahren", "to go (by vehicle)"), ("einkaufen", "to shop"), ("aufstehen", "to get up"), ("anrufen", "to phone"),
        ]),
        grammar("de-a1-trennbar", "Separable verbs", "aufstehen → Ich stehe um 7 Uhr auf.",
                "Many verbs have a prefix that moves to the END of the sentence: aufstehen → \"Ich stehe um sechs Uhr auf\", "
                "anrufen → \"Ich rufe den Arzt an\", einnehmen → \"Nehmen Sie die Tablette morgens ein\".",
                [("Ich stehe um 6 Uhr auf.", "I get up at 6."), ("Rufen Sie morgen an!", "Call tomorrow!"), ("Ich nehme die Tablette abends ein.", "I take the tablet in the evening.")],
                [("Ich stehe um sieben Uhr ＿.", ["auf", "an", "ein", "aus"], "auf", "I get up at seven."),
                 ("Ich rufe den Arzt ＿.", ["an", "auf", "ein", "mit"], "an", "I'm calling the doctor."),
                 ("Nehmen Sie die Tablette nach dem Essen ＿.", ["ein", "an", "auf", "aus"], "ein", "Take the tablet after the meal.")],
                [("Ich|rufe|morgen|die|Behörde|an", "I'll call the authority tomorrow.")]),
        grammar("de-a1-modal", "Can and must", "können · müssen + infinitive at the end",
                "Modal verbs take a second verb in the infinitive at the END: \"Ich kann Deutsch sprechen\", \"Sie müssen das Formular ausfüllen\". "
                "können: ich kann, du kannst, er kann. müssen: ich muss, du musst, er muss.",
                [("Ich kann ein bisschen Deutsch sprechen.", "I can speak a little German."), ("Sie müssen hier unterschreiben.", "You have to sign here."), ("Kann ich mit Karte zahlen?", "Can I pay by card?")],
                [("Ich ＿ heute arbeiten.", ["muss", "musst", "müssen", "müsst"], "muss", "I have to work today."),
                 ("＿ Sie mir helfen?", ["Können", "Kann", "Kannst", "Könnt"], "Können", "Can you help me?"),
                 ("Sie müssen das Formular ＿.", ["ausfüllen", "füllen aus", "ausgefüllt", "ausfüllt"], "ausfüllen", "You have to fill in the form.")],
                [("Ich|muss|einen|Termin|machen", "I have to make an appointment.")]),
    ]},
    {"title": "Kleidung & Farben", "icon": "🧥", "lessons": [
        vocab("de-a1-farben", "Colours & sizes", [
            ("rot", "red"), ("blau", "blue"), ("grün", "green"), ("gelb", "yellow"), ("schwarz", "black"), ("weiß", "white"),
            ("groß", "big"), ("klein", "small"), ("billig", "cheap"), ("teuer", "expensive"),
        ]),
        vocab("de-a1-kleidung", "Clothes", [
            ("die Hose", "trousers"), ("das Hemd", "shirt"), ("das Kleid", "dress"), ("die Jacke", "jacket"), ("der Mantel", "coat"),
            ("die Schuhe", "shoes"), ("die Tasche", "bag"), ("der Kittel", "white coat / lab coat"),
        ]),
        grammar("de-a1-kosten", "One or several: what does it cost?", "Was kostet …? · Was kosten …?",
                "One thing: \"Was kostet die Hose?\". Several: \"Was kosten die Schuhe?\". In the plural every noun takes die. Plurals have several endings "
                "(das Kind → die Kinder, die Tablette → die Tabletten, das Hemd → die Hemden), so learn the plural with the word.",
                [("Was kostet die Jacke?", "How much is the jacket?"), ("Was kosten die Schuhe?", "How much are the shoes?"),
                 ("Die Tabletten kosten fünf Euro.", "The tablets cost five euros."), ("Haben Sie das auch in Blau?", "Do you also have that in blue?")],
                [("Was ＿ die Schuhe?", ["kosten", "kostet", "koste", "kostest"], "kosten", "How much are the shoes?"),
                 ("Was ＿ das Hemd?", ["kostet", "kosten", "koste", "kostest"], "kostet", "How much is the shirt?"),
                 ("zwei ＿", ["Tabletten", "Tablette", "Tabletter", "Tabletts"], "Tabletten", "two tablets")],
                [("Haben|Sie|das|auch|in|Schwarz?", "Do you also have that in black?")]),
    ]},
    {"title": "Unterwegs", "icon": "🚆", "lessons": [
        vocab("de-a1-verkehr", "Getting around", [
            ("der Bus", "bus"), ("der Zug", "train"), ("die U-Bahn", "underground"), ("das Auto", "car"), ("das Fahrrad", "bicycle"),
            ("die Fahrkarte", "ticket"), ("der Bahnhof", "station"), ("die Haltestelle", "stop"), ("das Gleis", "platform / track"),
        ]),
        vocab("de-a1-orte", "In town", [
            ("links", "left"), ("rechts", "right"), ("geradeaus", "straight on"), ("die Straße", "street"), ("das Krankenhaus", "hospital"),
            ("die Post", "post office"), ("die Bank", "bank"), ("der Supermarkt", "supermarket"), ("neben", "next to"),
        ]),
        grammar("de-a1-weg", "Asking the way", "Wie komme ich zum …? / zur …?",
                "To ask the way: \"Wie komme ich zum Bahnhof?\". Use zum for der and das words, zur for die words: zum Bahnhof, zum Krankenhaus, zur Apotheke. "
                "For transport: \"mit dem Bus\", \"mit der U-Bahn\", but \"zu Fuß\" (on foot).",
                [("Entschuldigung, wie komme ich zum Bahnhof?", "Excuse me, how do I get to the station?"), ("Wo ist die nächste Apotheke?", "Where is the nearest pharmacy?"),
                 ("Gehen Sie geradeaus und dann links.", "Go straight on and then left."), ("Ich fahre mit dem Bus.", "I go by bus.")],
                [("Wie komme ich ＿ Apotheke?", ["zur", "zum", "in", "mit"], "zur", "How do I get to the pharmacy?"),
                 ("Wie komme ich ＿ Krankenhaus?", ["zum", "zur", "in", "mit"], "zum", "How do I get to the hospital?"),
                 ("Ich fahre ＿ dem Zug.", ["mit", "zu", "aus", "an"], "mit", "I go by train.")],
                [("Gehen|Sie|hier|rechts.", "Turn right here."), ("Wo|ist|die|nächste|Haltestelle?", "Where is the nearest stop?")]),
        text("de-a1-h-bahnhof", "Listening: at the station",
             "Achtung an Gleis sieben! Der Zug nach Stuttgart, Abfahrt zehn Uhr zwanzig, hat heute fünfzehn Minuten Verspätung. Bitte warten Sie an Gleis sieben.",
             "Attention on platform seven! The train to Stuttgart, departure 10:20, is fifteen minutes late today. Please wait on platform seven.",
             [("Where is the train going?", ["Stuttgart", "Frankfurt", "Hamburg", "Berlin"], "Stuttgart"), ("Which platform?", ["7", "17", "10", "15"], "7"),
              ("How late is the train?", ["15 minutes", "50 minutes", "5 minutes", "20 minutes"], "15 minutes")], listening=True),
    ]},
    {"title": "Freizeit & Termine", "icon": "📅", "lessons": [
        vocab("de-a1-hobbys", "Free time", [
            ("lesen", "to read"), ("kochen", "to cook"), ("schwimmen", "to swim"), ("spielen", "to play"), ("tanzen", "to dance"),
            ("Musik hören", "to listen to music"), ("spazieren gehen", "to go for a walk"), ("Freunde treffen", "to meet friends"),
        ]),
        grammar("de-a1-gern", "What I like doing", "gern · lieber",
                "Put gern after the verb to say you like doing something: \"Ich koche gern\". lieber means you prefer it: \"Ich lese lieber\". "
                "To say you don't like it: nicht gern. Some verbs change their vowel: ich lese, du liest, er liest; ich treffe, du triffst.",
                [("Ich koche gern.", "I like cooking."), ("Ich trinke lieber Tee.", "I prefer tea."), ("Was machen Sie gern?", "What do you like doing?"),
                 ("Er liest nicht gern.", "He doesn't like reading.")],
                [("Ich schwimme ＿.", ["gern", "lieb", "möchte", "viele"], "gern", "I like swimming."),
                 ("Ich trinke ＿ Tee als Kaffee.", ["lieber", "gern", "nicht", "kein"], "lieber", "I prefer tea to coffee."),
                 ("Meine Schwester ＿ gern.", ["liest", "lest", "lesen", "lese"], "liest", "My sister likes reading.")],
                [("Am|Sonntag|treffe|ich|Freunde.", "On Sunday I meet friends.")]),
        vocab("de-a1-monate", "Months", [
            ("Januar", "January"), ("Februar", "February"), ("März", "March"), ("April", "April"), ("Mai", "May"), ("Juni", "June"),
            ("Juli", "July"), ("August", "August"), ("September", "September"), ("Oktober", "October"), ("November", "November"), ("Dezember", "December"),
        ]),
        grammar("de-a1-zeit", "When? am, um, im", "am Montag · um 9 Uhr · im Mai",
                "am for days and dates (am Montag, am vierten März), um for clock times (um 9 Uhr), im for months and seasons (im Mai, im Winter). "
                "From … to …: von 9 bis 17 Uhr. If the time comes first, the verb stays second: \"Am Montag arbeite ich\".",
                [("Der Termin ist am Dienstag um 10 Uhr.", "The appointment is on Tuesday at 10."), ("Ich habe im Juli Urlaub.", "I'm on holiday in July."),
                 ("Die Apotheke ist von 8 bis 18 Uhr geöffnet.", "The pharmacy is open from 8 to 6."), ("Geht es auch am Freitag?", "Would Friday work too?")],
                [("Der Kurs beginnt ＿ 9 Uhr.", ["um", "am", "im", "bis"], "um", "The class starts at 9."),
                 ("Ich komme ＿ Mittwoch.", ["am", "um", "im", "zum"], "am", "I'm coming on Wednesday."),
                 ("＿ August fahren wir nach Algerien.", ["Im", "Am", "Um", "Von"], "Im", "In August we go to Algeria."),
                 ("Wir arbeiten von 8 ＿ 16 Uhr.", ["bis", "um", "am", "nach"], "bis", "We work from 8 to 4.")],
                [("Am|Montag|habe|ich|einen|Termin.", "On Monday I have an appointment.")]),
        text("de-a1-h-termin", "Listening: a voice message",
             "Guten Tag, Frau Haddad. Hier ist die Praxis Doktor Klein. Ihr Termin am Montag geht leider nicht. Können Sie am Mittwoch um halb neun kommen? Bitte rufen Sie uns an. Danke, auf Wiederhören!",
             "Hello Ms Haddad. This is Dr Klein's practice. Unfortunately your appointment on Monday isn't possible. Can you come on Wednesday at half past eight? Please call us. Thank you, goodbye!",
             [("Who is calling?", ["A doctor's practice", "A pharmacy", "A school", "A friend"], "A doctor's practice"),
              ("What is the new appointment?", ["Wednesday, 8:30", "Wednesday, 9:30", "Monday, 8:30", "Friday, 9:00"], "Wednesday, 8:30"),
              ("What should Ms Haddad do?", ["Call back", "Write an e-mail", "Come on Monday", "Nothing"], "Call back")], listening=True),
    ]},
    {"title": "Gestern", "icon": "⏪", "lessons": [
        vocab("de-a1-gestern", "Yesterday & co.", [
            ("gestern", "yesterday"), ("letzte Woche", "last week"), ("am Wochenende", "at the weekend"), ("früher", "in the past"),
            ("jetzt", "now"), ("später", "later"), ("immer", "always"), ("manchmal", "sometimes"), ("nie", "never"),
        ]),
        grammar("de-a1-war", "I was, I had", "ich war · ich hatte",
                "These two past forms are used all the time. sein: ich war, du warst, er/sie war, wir waren, Sie waren. "
                "haben: ich hatte, du hattest, er/sie hatte, wir hatten, Sie hatten. ich and er/sie always share the same form.",
                [("Gestern war ich krank.", "Yesterday I was ill."), ("Ich hatte Kopfschmerzen.", "I had a headache."),
                 ("Wo waren Sie gestern?", "Where were you yesterday?"), ("Wir hatten keine Zeit.", "We had no time.")],
                [("Gestern ＿ ich in Berlin.", ["war", "bin", "waren", "warst"], "war", "Yesterday I was in Berlin."),
                 ("Wir ＿ viel Arbeit.", ["hatten", "hatte", "hattest", "waren"], "hatten", "We had a lot of work."),
                 ("Wo ＿ du?", ["warst", "war", "waren", "hattest"], "warst", "Where were you?")],
                [("Am|Sonntag|war|ich|zu|Hause.", "On Sunday I was at home.")]),
        vocab("de-a1-perfekt", "Ready-made past sentences", [
            ("Ich habe gearbeitet.", "I worked."), ("Ich habe gegessen.", "I ate."), ("Ich habe geschlafen.", "I slept."),
            ("Ich habe eingekauft.", "I went shopping."), ("Ich bin gekommen.", "I came."), ("Ich bin gefahren.", "I went (by vehicle)."),
        ]),
        text("de-a1-r-wochenende", "Reading: my weekend",
             "Liebe Sara, mein Wochenende war schön! Am Samstag habe ich eingekauft und gekocht. Am Abend waren meine Freunde da. Am Sonntag war ich müde und habe lange geschlafen. Und du? Wie war dein Wochenende? Liebe Grüße, Nadia",
             "Dear Sara, my weekend was lovely! On Saturday I went shopping and cooked. In the evening my friends were there. On Sunday I was tired and slept late. And you? How was your weekend? Love, Nadia",
             [("What did Nadia do on Saturday?", ["Shopped and cooked", "Worked", "Travelled", "Slept late"], "Shopped and cooked"),
              ("Who came in the evening?", ["Her friends", "Her parents", "Sara", "Nobody"], "Her friends"),
              ("How was she on Sunday?", ["Tired", "Ill", "Angry", "At work"], "Tired")]),
    ]},
    # same tasks as the Goethe-Zertifikat A1 "Start Deutsch 1"; all texts written for Senri. Questions are in German, as in the exam.
    {"title": "Prüfung A1", "icon": "🎓", "lessons": [
        vocab("de-a1-ex-woerter", "Words of the exam", [
            ("die Prüfung", "exam"), ("hören", "to listen"), ("lesen", "to read"), ("schreiben", "to write"), ("sprechen", "to speak"),
            ("richtig", "true / right"), ("falsch", "false / wrong"), ("ankreuzen", "to tick"), ("die Aufgabe", "task"), ("die Antwort", "answer"),
        ]),
        text("de-a1-ex-h1", "Hören 1: short conversations",
             "Entschuldigung, wo ist Zimmer zwölf? – Im zweiten Stock. Gehen Sie links und dann geradeaus. – Danke! Ist Frau Berger schon da? – Nein, sie kommt erst um elf.",
             "Excuse me, where is room twelve? – On the second floor. Go left and then straight on. – Thank you! Is Ms Berger already here? – No, she's not coming until eleven.",
             [("Welches Zimmer sucht der Mann?", ["Zimmer 12", "Zimmer 2", "Zimmer 20"], "Zimmer 12"),
              ("Wo ist das Zimmer?", ["Im zweiten Stock", "Im ersten Stock", "Im dritten Stock"], "Im zweiten Stock"),
              ("Wann kommt Frau Berger?", ["Um 11 Uhr", "Um 12 Uhr", "Um 10 Uhr"], "Um 11 Uhr")], listening=True),
        text("de-a1-ex-h2", "Hören 2: announcements",
             "Liebe Kundinnen und Kunden! Heute im Angebot: ein Kilo Äpfel für nur einen Euro neunzig. Unser Supermarkt schließt heute schon um achtzehn Uhr. Morgen ist Feiertag, da sind wir geschlossen.",
             "Dear customers! On offer today: a kilo of apples for only one euro ninety. Our supermarket closes at 6 p.m. today. Tomorrow is a public holiday and we are closed.",
             [("Ein Kilo Äpfel kostet 1,90 Euro.", ["Richtig", "Falsch"], "Richtig"), ("Der Supermarkt ist heute bis 20 Uhr offen.", ["Richtig", "Falsch"], "Falsch"),
              ("Morgen ist der Supermarkt geschlossen.", ["Richtig", "Falsch"], "Richtig")], listening=True),
        text("de-a1-ex-h3", "Hören 3: a phone message",
             "Hallo Karim, hier ist Julia. Wir treffen uns heute nicht am Kino, sondern am Bahnhof. Der Film beginnt um acht, also komm bitte um halb acht. Meine neue Nummer ist null eins sieben sechs, vier drei zwei. Bis später!",
             "Hi Karim, this is Julia. We're not meeting at the cinema today but at the station. The film starts at eight, so please come at half past seven. My new number is 0176 432. See you later!",
             [("Wo treffen sie sich?", ["Am Bahnhof", "Am Kino", "Bei Julia"], "Am Bahnhof"), ("Wann soll Karim kommen?", ["Um 19:30 Uhr", "Um 20:30 Uhr", "Um 20:00 Uhr"], "Um 19:30 Uhr"),
              ("Wie ist Julias Nummer?", ["0176 432", "0167 432", "0176 423"], "0176 432")], listening=True),
        text("de-a1-ex-l1", "Lesen 1: an e-mail",
             "Liebe Frau Haddad, der Deutschkurs beginnt am Montag, 4. Mai, um 9 Uhr. Der Kurs ist in Raum 15. Bitte bringen Sie Ihren Pass und das Kursbuch mit. Am Freitag ist kein Unterricht. Mit freundlichen Grüßen, Peter Wolf, Sprachschule Aktiv",
             "Dear Ms Haddad, the German course starts on Monday, 4 May, at 9. The class is in room 15. Please bring your passport and the course book. There is no class on Friday. Kind regards, Peter Wolf, Aktiv language school",
             [("Der Kurs beginnt am Montag.", ["Richtig", "Falsch"], "Richtig"), ("Frau Haddad braucht ihren Pass.", ["Richtig", "Falsch"], "Richtig"),
              ("Am Freitag ist auch Unterricht.", ["Richtig", "Falsch"], "Falsch")]),
        text("de-a1-ex-l2", "Lesen 2: choosing an advert",
             "Anzeige A: Zimmer frei! 18 Quadratmeter, 350 Euro, neben der Universität. Telefon 0711 / 2233. – Anzeige B: Deutsch lernen am Abend, Montag und Mittwoch von 18 bis 20 Uhr. – Anzeige C: Apotheke sucht Hilfe, drei Tage pro Woche.",
             "Ad A: Room available! 18 square metres, 350 euros, next to the university. Phone 0711 / 2233. – Ad B: Learn German in the evening, Monday and Wednesday from 6 to 8 p.m. – Ad C: Pharmacy seeks help, three days a week.",
             [("Sie suchen eine Arbeit. Welche Anzeige passt?", ["Anzeige C", "Anzeige A", "Anzeige B"], "Anzeige C"),
              ("Sie arbeiten bis 17 Uhr und möchten Deutsch lernen.", ["Anzeige B", "Anzeige A", "Anzeige C"], "Anzeige B"),
              ("Sie suchen ein Zimmer.", ["Anzeige A", "Anzeige B", "Anzeige C"], "Anzeige A")]),
        text("de-a1-ex-l3", "Lesen 3: signs",
             "An der Apotheke: Montag bis Freitag 8 bis 18 Uhr, Samstag 9 bis 13 Uhr, Sonntag geschlossen. – An der Arztpraxis: Die Praxis ist vom 1. bis 14. August geschlossen. – Im Krankenhaus: Hier bitte nicht rauchen!",
             "At the pharmacy: Monday to Friday 8 to 6, Saturday 9 to 1, closed on Sunday. – At the doctor's practice: The practice is closed from 1 to 14 August. – In the hospital: No smoking here, please!",
             [("Am Samstag um 15 Uhr ist die Apotheke offen.", ["Richtig", "Falsch"], "Falsch"), ("Am 10. August ist die Praxis geschlossen.", ["Richtig", "Falsch"], "Richtig"),
              ("Im Krankenhaus darf man rauchen.", ["Richtig", "Falsch"], "Falsch")]),
        writing("de-a1-ex-formular", "Schreiben 1: filling in a form", "Name · Geburtsort · Adresse · Postleitzahl",
                "In the exam you read a few lines about a person and fill in five fields of a form. Copy carefully: no full sentences. "
                "Here is the person: Karim Mansouri was born in Oran and lives in Stuttgart, Gartenstraße 8, postcode 70182. He is married, has two children, and pays by card.",
                [("Karim Mansouri", "first name + surname"), ("geboren in Oran", "born in Oran"), ("Gartenstraße 8, 70182 Stuttgart", "address: street + number, postcode + city"), ("verheiratet, zwei Kinder", "married, two children")],
                [("Karim Mansouri, born in Oran → Familienname:", "Mansouri"), ("Karim Mansouri, born in Oran → Geburtsort:", "Oran"),
                 ("Gartenstraße 8, 70182 Stuttgart → Postleitzahl:", "70182"), ("Karim is married → Familienstand:", "verheiratet"),
                 ("Karim has two children → Anzahl der Kinder (in digits):", "2")]),
        writing("de-a1-ex-nachricht", "Schreiben 2: a short message", "Liebe … / Sehr geehrte … → 3 points → Grüße",
                "You write about 30 words and must answer three given points. Count them: one missing point costs marks. Frame: greeting, one or two sentences per point, closing, your name. "
                "To a friend: \"Liebe Anna, … Viele Grüße\". To an office: \"Sehr geehrte Damen und Herren, … Mit freundlichen Grüßen\". "
                "Then write your own message by hand and show it to a teacher: Senri cannot correct a free text.",
                [("Sehr geehrte Damen und Herren,", "Dear Sir or Madam,"), ("ich möchte einen Deutschkurs machen.", "I would like to take a German course."),
                 ("Wann beginnt der Kurs?", "When does the course start?"), ("Was kostet der Kurs?", "How much does the course cost?"), ("Mit freundlichen Grüßen", "Kind regards")],
                [("Write: When does the course start?", "Wann beginnt der Kurs?"), ("Write: How much does the course cost?", "Was kostet der Kurs?"), ("Write the formal closing: Kind regards", "Mit freundlichen Grüßen")],
                [("Ich|möchte|einen|Deutschkurs|machen.", "I would like to take a German course."), ("Leider|kann|ich|am|Montag|nicht|kommen.", "Unfortunately I can't come on Monday.")]),
        grammar("de-a1-ex-s1", "Sprechen 1: introducing yourself", "Name · Alter · Land · Wohnort · Sprachen · Beruf · Hobby",
                "You introduce yourself with these seven key words, then spell a word and say a number. Prepare it until it comes by itself. "
                "Listen to each sentence, say it aloud, then replace it with your own details. You can record yourself in the Speaking Lab.",
                [("Ich heiße Amina Haddad.", "My name is Amina Haddad."), ("Ich bin dreißig Jahre alt.", "I'm thirty years old."), ("Ich komme aus Algerien.", "I come from Algeria."),
                 ("Ich wohne in Algier.", "I live in Algiers."), ("Ich spreche Arabisch und Französisch.", "I speak Arabic and French."), ("Ich bin Apothekerin von Beruf.", "I'm a pharmacist by profession."),
                 ("Ich lese gern.", "I like reading.")],
                [("Ich komme ＿ Algerien.", ["aus", "in", "von", "nach"], "aus", "I come from Algeria."), ("Ich bin Apothekerin ＿ Beruf.", ["von", "aus", "mit", "für"], "von", "I'm a pharmacist by profession."),
                 ("Ich bin dreißig Jahre ＿.", ["alt", "groß", "viel", "lang"], "alt", "I'm thirty years old.")],
                [("Ich|spreche|Arabisch|und|Französisch.", "I speak Arabic and French.")]),
        grammar("de-a1-ex-s2", "Sprechen 2: asking and answering", "card → question → answer",
                "You draw a card with a word, for example \"Brot\" in the topic \"food\". You ask the other person a question with that word, and you answer theirs. "
                "Any simple correct question works: verb first, or a W-word first.",
                [("Essen Sie gern Brot?", "Do you like eating bread?"), ("Ja, ich esse jeden Tag Brot.", "Yes, I eat bread every day."), ("Wann frühstücken Sie am Sonntag?", "When do you have breakfast on Sunday?"),
                 ("Ich frühstücke um zehn Uhr.", "I have breakfast at ten.")],
                [("＿ Sie gern Fisch?", ["Essen", "Isst", "Esse", "Gegessen"], "Essen", "Do you like eating fish?"), ("＿ beginnt Ihre Arbeit?", ["Wann", "Wer", "Woher", "Welche"], "Wann", "When does your work start?"),
                 ("＿ kaufen Sie Brot?", ["Wo", "Wer", "Woher", "Welche"], "Wo", "Where do you buy bread?")],
                [("Was|trinken|Sie|zum|Frühstück?", "What do you drink at breakfast?")]),
        grammar("de-a1-ex-s3", "Sprechen 3: making a request", "Können Sie bitte …? · Kann ich bitte …?",
                "You draw a card with a picture, for example a glass of water, and ask for it politely. The other person reacts. "
                "Always add bitte, and learn two reactions: \"Ja, gern\" and \"Tut mir leid, das geht nicht\".",
                [("Können Sie mir bitte helfen?", "Can you help me, please?"), ("Kann ich bitte ein Glas Wasser haben?", "Can I have a glass of water, please?"), ("Ja, gern.", "Yes, of course."),
                 ("Tut mir leid, das geht nicht.", "I'm sorry, that's not possible.")],
                [("＿ Sie bitte das Fenster öffnen?", ["Können", "Kann", "Kannst", "Könnt"], "Können", "Can you open the window, please?"), ("＿ ich bitte den Stift haben?", ["Kann", "Können", "Kannst", "Könnt"], "Kann", "Can I have the pen, please?"),
                 ("Tut mir ＿, das geht nicht.", ["leid", "gut", "weh", "gern"], "leid", "I'm sorry, that's not possible.")],
                [("Können|Sie|bitte|langsam|sprechen?", "Can you speak slowly, please?")]),
    ]},
]

A2 = [
    {"title": "Beim Arzt", "icon": "🩺", "lessons": [
        vocab("de-a2-gesundheit", "Health", [
            ("der Arzt", "doctor (m)"), ("die Ärztin", "doctor (f)"), ("die Praxis", "doctor's surgery"), ("die Krankenkasse", "health insurance"),
            ("die Versichertenkarte", "health insurance card"), ("das Rezept", "prescription"), ("die Krankmeldung", "sick note"),
            ("das Fieber", "fever"), ("der Husten", "cough"),
        ]),
        grammar("de-a2-schmerzen", "Saying what hurts", "Ich habe …schmerzen · Mir tut … weh",
                "Two common ways: \"Ich habe Kopfschmerzen / Bauchschmerzen\" or \"Mir tut der Kopf weh\" "
                "(literally \"the head hurts me\"). Plural: \"Mir tun die Füße weh\".",
                [("Ich habe Kopfschmerzen.", "I have a headache."), ("Mir tut der Bauch weh.", "My stomach hurts."), ("Ich habe seit gestern Fieber.", "I've had a fever since yesterday.")],
                [("Ich habe ＿.", ["Kopfschmerzen", "Kopfweh tun", "Kopf weh", "Kopfschmerz haben"], "Kopfschmerzen", "I have a headache."),
                 ("＿ tut der Rücken weh.", ["Mir", "Ich", "Mich", "Mein"], "Mir", "My back hurts."),
                 ("Ich habe ＿ drei Tagen Husten.", ["seit", "vor", "für", "ab"], "seit", "I've had a cough for three days.")],
                [("Mir|tut|der|Hals|weh", "My throat hurts.")]),
        grammar("de-a2-imperativ", "Instructions", "Imperativ mit Sie: Nehmen Sie…!",
                "Doctors, pharmacists and officials give instructions with the verb first + Sie: \"Nehmen Sie die Tabletten dreimal täglich\", "
                "\"Bringen Sie Ihren Pass mit\", \"Warten Sie bitte hier\".",
                [("Nehmen Sie zwei Tabletten pro Tag.", "Take two tablets a day."), ("Trinken Sie viel Wasser.", "Drink a lot of water."), ("Bringen Sie die Versichertenkarte mit.", "Bring your health insurance card.")],
                [("＿ Sie bitte Platz.", ["Nehmen", "Nimmst", "Nimmt", "Nehme"], "Nehmen", "Please take a seat."),
                 ("Warten ＿ bitte draußen.", ["Sie", "du", "Ihnen", "er"], "Sie", "Please wait outside."),
                 ("Bringen Sie den Pass ＿.", ["mit", "an", "ein", "auf"], "mit", "Bring your passport with you.")],
                [("Trinken|Sie|viel|Wasser", "Drink a lot of water.")]),
    ]},
    {"title": "Ämter & Termine", "icon": "🏛️", "lessons": [
        vocab("de-a2-amt", "Offices & paperwork", [
            ("das Bürgeramt", "citizens' office"), ("die Ausländerbehörde", "immigration office"), ("das Jobcenter", "job centre (benefits)"),
            ("der Termin", "appointment"), ("der Antrag", "application"), ("die Aufenthaltserlaubnis", "residence permit"),
            ("der Reisepass", "passport"), ("die Anmeldung", "address registration"), ("die Approbation", "licence to practise (pharmacist, doctor)"),
        ]),
        grammar("de-a2-perfekt-haben", "What did you do?", "Perfekt mit haben: Ich habe … gemacht",
                "The spoken past is haben + past participle at the END: \"Ich habe den Antrag ausgefüllt\". "
                "Regular: ge-…-t (machen → gemacht). Irregular: ge-…-en (schreiben → geschrieben, sehen → gesehen).",
                [("Ich habe einen Termin gemacht.", "I made an appointment."), ("Haben Sie den Brief bekommen?", "Did you receive the letter?"), ("Ich habe Pharmazie studiert.", "I studied pharmacy.")],
                [("Ich ＿ gestern angerufen.", ["habe", "bin", "hat", "haben"], "habe", "I called yesterday."),
                 ("Wir haben den Antrag ＿.", ["geschickt", "schicken", "geschickten", "schickt"], "geschickt", "We sent the application."),
                 ("Ich habe fünf Jahre Pharmazie ＿.", ["studiert", "gestudiert", "studieren", "studierte"], "studiert", "I studied pharmacy for five years.")],
                [("Ich|habe|alle|Dokumente|mitgebracht", "I brought all the documents.")]),
        grammar("de-a2-perfekt-sein", "Where did you go?", "Perfekt mit sein: Ich bin … gefahren",
                "Verbs of movement and change of state take sein: gehen → ich bin gegangen, fahren → ich bin gefahren, "
                "kommen → ich bin gekommen, umziehen → ich bin umgezogen, einreisen → ich bin eingereist.",
                [("Ich bin 2023 nach Deutschland gekommen.", "I came to Germany in 2023."), ("Wir sind letzten Monat umgezogen.", "We moved last month.")],
                [("Ich ＿ nach Berlin gezogen.", ["bin", "habe", "hat", "ist"], "bin", "I moved to Berlin."),
                 ("Er ist zum Amt ＿.", ["gegangen", "gegeht", "gehen", "ging"], "gegangen", "He went to the office."),
                 ("Wann ＿ Sie eingereist?", ["sind", "haben", "ist", "hat"], "sind", "When did you enter the country?")],
                [("Wir|sind|letzte|Woche|umgezogen", "We moved last week.")]),
        reading("de-a2-r-auslaenderbehoerde", "Reading: a letter from the immigration office", [
            ("Sehr", "very"), ("geehrte", "dear"), ("Frau", "Ms"), ("Haddad,", "Haddad"), ("Ihre", "your"),
            ("Aufenthaltserlaubnis", "residence permit"), ("endet", "ends"), ("am", "on the"), ("30.", "30th"), ("Juni.", "June"),
            ("Bitte", "please"), ("kommen", "come"), ("Sie", "you"), ("am", "on"), ("Dienstag", "Tuesday"), ("um", "at"),
            ("9", "9"), ("Uhr", "o'clock"), ("in", "to"), ("Zimmer", "room"), ("214.", "214"), ("Bringen", "bring"), ("Sie", "you"),
            ("Ihren", "your"), ("Reisepass,", "passport"), ("ein", "a"), ("biometrisches", "biometric"), ("Foto", "photo"),
            ("und", "and"), ("Ihren", "your"), ("Arbeitsvertrag", "employment contract"), ("mit.", "along"),
        ], "Dear Ms Haddad, your residence permit ends on 30 June. Please come on Tuesday at 9 o'clock to room 214. Bring your passport, a biometric photo and your employment contract.",
            [("Why does Ms Haddad get this letter?", ["Her residence permit is ending", "She has a fine", "She found a job", "She moved"], "Her residence permit is ending"),
             ("When is the appointment?", ["Tuesday at 9", "June 30 at 9", "Monday at 2", "Tuesday at 2"], "Tuesday at 9"),
             ("What must she bring?", ["Passport, photo and employment contract", "Only her ID card", "Her diploma", "Nothing"], "Passport, photo and employment contract")]),
    ]},
    {"title": "Arbeit & Wohnung", "icon": "💼", "lessons": [
        vocab("de-a2-arbeit", "Work", [
            ("die Stelle", "job / position"), ("die Bewerbung", "job application"), ("der Lebenslauf", "CV"),
            ("das Vorstellungsgespräch", "job interview"), ("der Arbeitsvertrag", "employment contract"), ("das Gehalt", "salary"),
            ("die Probezeit", "probation period"), ("der Kollege", "colleague (m)"), ("die Kollegin", "colleague (f)"),
        ]),
        grammar("de-a2-weil", "Because…", "weil + verb at the end",
                "After weil (because), the conjugated verb goes to the END: \"Ich lerne Deutsch, weil ich hier als Apothekerin arbeiten möchte\". "
                "Denn (also \"because\") keeps normal word order: \"…, denn ich möchte hier arbeiten\".",
                [("Ich komme später, weil der Bus Verspätung hat.", "I'm late because the bus is delayed."), ("Ich lerne Deutsch, weil ich die Approbation brauche.", "I'm learning German because I need the licence to practise.")],
                [("Ich bin müde, weil ich viel ＿.", ["arbeite", "arbeiten", "arbeitet", "gearbeitet"], "arbeite", "I'm tired because I work a lot."),
                 ("Er fehlt heute, ＿ er krank ist.", ["weil", "denn", "aber", "und"], "weil", "He's absent today because he's ill."),
                 ("Ich lerne Deutsch, weil ich hier arbeiten ＿.", ["möchte", "möchten", "will möchte", "mag"], "möchte", "I'm learning German because I want to work here.")],
                [("Ich|komme|nicht,|weil|ich|krank|bin", "I'm not coming because I'm ill.")]),
        grammar("de-a2-dativ", "With, at, to", "Dativ: mit dem Bus · bei der Arbeit · zum Amt",
                "After mit, bei, nach, von, zu, seit, aus the article changes: der/das → dem, die → der, plural → den. "
                "Short forms: zum, zur, beim. \"Ich fahre mit dem Bus zur Apotheke\".",
                [("Ich fahre mit dem Fahrrad.", "I go by bike."), ("Ich arbeite bei einer Apotheke.", "I work at a pharmacy."), ("Ich muss zum Jobcenter.", "I have to go to the job centre.")],
                [("Ich fahre mit ＿ Bus.", ["dem", "der", "den", "das"], "dem", "I take the bus."),
                 ("Sie arbeitet bei ＿ Post.", ["der", "dem", "die", "den"], "der", "She works at the post office."),
                 ("Ich gehe ＿ Arzt.", ["zum", "zur", "zu", "beim"], "zum", "I'm going to the doctor.")],
                [("Ich|fahre|mit|der|U-Bahn|zur|Arbeit", "I take the underground to work.")]),
        reading("de-a2-r-anzeige", "Reading: a flat advert", [
            ("2-Zimmer-Wohnung,", "2-room flat"), ("55", "55"), ("m²,", "square metres"), ("3.", "3rd"), ("Stock,", "floor"),
            ("mit", "with"), ("Balkon.", "balcony"), ("Kaltmiete", "rent without utilities"), ("620", "620"), ("Euro,", "euros"),
            ("Nebenkosten", "utilities"), ("150", "150"), ("Euro.", "euros"), ("Kaution:", "deposit"), ("drei", "three"),
            ("Monatsmieten.", "months' rent"), ("Besichtigung", "viewing"), ("am", "on"), ("Samstag", "Saturday"), ("um", "at"),
            ("11", "11"), ("Uhr.", "o'clock"),
        ], "2-room flat, 55 m², 3rd floor, with balcony. Rent 620 euros without utilities, utilities 150 euros. Deposit: three months' rent. Viewing on Saturday at 11 o'clock.",
            [("What is the total monthly rent (warm)?", ["770 euros", "620 euros", "150 euros", "1860 euros"], "770 euros"),
             ("How big is the deposit?", ["Three months' rent", "One month's rent", "150 euros", "No deposit"], "Three months' rent"),
             ("When is the viewing?", ["Saturday at 11", "Sunday at 11", "Saturday at 3", "Every day"], "Saturday at 11")]),
    ]},
]

B1 = [
    {"title": "Briefe & E-Mails", "icon": "✉️", "lessons": [
        grammar("de-b1-formell", "Formal emails (DTZ)", "Sehr geehrte Damen und Herren, … Mit freundlichen Grüßen",
                "The DTZ asks for a short letter or email. Formal: \"Sehr geehrte Damen und Herren,\" (or \"Sehr geehrte Frau Weber,\" / "
                "\"Sehr geehrter Herr Klein,\"), say why you write, ask your question, end with \"Mit freundlichen Grüßen\" + name.",
                [("Sehr geehrte Damen und Herren,", "Dear Sir or Madam,"), ("ich schreibe Ihnen, weil ich einen Termin brauche.", "I'm writing because I need an appointment."), ("Mit freundlichen Grüßen", "Yours sincerely")],
                [("Sehr ＿ Herr Becker,", ["geehrter", "geehrte", "lieber", "liebe"], "geehrter", "Dear Mr Becker,"),
                 ("Mit ＿ Grüßen", ["freundlichen", "freundliche", "viele", "lieben"], "freundlichen", "Yours sincerely"),
                 ("Ich schreibe Ihnen, ＿ ich eine Frage habe.", ["weil", "denn", "dass", "ob"], "weil", "I'm writing to you because I have a question.")],
                [("Ich|möchte|meinen|Termin|verschieben", "I would like to postpone my appointment.")]),
        grammar("de-b1-konjunktiv", "Polite requests", "Konjunktiv II: Könnten Sie…? · Ich würde gern…",
                "For polite requests use Konjunktiv II: \"Könnten Sie mir bitte helfen?\", \"Würden Sie mir das erklären?\", "
                "\"Ich würde gern einen Termin vereinbaren\", \"Ich hätte eine Frage\".",
                [("Könnten Sie mir bitte einen Termin geben?", "Could you please give me an appointment?"), ("Ich würde gern in einer Apotheke arbeiten.", "I would like to work in a pharmacy.")],
                [("＿ Sie mir bitte helfen?", ["Könnten", "Können würden", "Konnten", "Kann"], "Könnten", "Could you please help me?"),
                 ("Ich ＿ gern einen Termin vereinbaren.", ["würde", "werde", "wurde", "wäre"], "würde", "I would like to make an appointment."),
                 ("Ich ＿ eine Frage zu meinem Antrag.", ["hätte", "habe gern", "hatte", "würde"], "hätte", "I would have a question about my application.")],
                [("Könnten|Sie|mir|das|bitte|erklären?", "Could you please explain that to me?")]),
        grammar("de-b1-dass", "That…", "dass + verb at the end",
                "Dass introduces what you say, think or are told; the verb goes to the end: \"Ich habe gehört, dass der Kurs ausfällt\".",
                [("Ich hoffe, dass ich die Prüfung bestehe.", "I hope I pass the exam."), ("Er sagt, dass er morgen kommt.", "He says he's coming tomorrow.")],
                [("Ich glaube, dass der Termin morgen ＿.", ["ist", "sein", "wird sein", "war ist"], "ist", "I think the appointment is tomorrow."),
                 ("Wussten Sie, ＿ das Amt freitags geschlossen ist?", ["dass", "das", "ob", "weil"], "dass", "Did you know the office is closed on Fridays?"),
                 ("Ich hoffe, dass Sie mir ＿ können.", ["helfen", "helfe", "hilft", "geholfen"], "helfen", "I hope you can help me.")],
                [("Ich|freue|mich,|dass|Sie|kommen", "I'm glad you're coming.")]),
    ]},
    {"title": "Leben in Deutschland", "icon": "🇩🇪", "lessons": [
        vocab("de-b1-staat", "State & society", [
            ("die Demokratie", "democracy"), ("das Grundgesetz", "constitution (Basic Law)"), ("die Wahl", "election"),
            ("der Bundestag", "federal parliament"), ("das Bundesland", "federal state"), ("die Gleichberechtigung", "equal rights"),
            ("die Religionsfreiheit", "freedom of religion"), ("die Meinungsfreiheit", "freedom of expression"), ("die Steuern", "taxes"),
        ]),
        grammar("de-b1-passiv", "It is done…", "Passiv Präsens: wird + Partizip II",
                "The passive focuses on what happens: werden + past participle at the end. "
                "\"Der Bundestag wird alle vier Jahre gewählt\", \"Das Rezept wird in der Apotheke eingelöst\".",
                [("Der Bundestag wird alle vier Jahre gewählt.", "The Bundestag is elected every four years."), ("Der Antrag wird geprüft.", "The application is being examined.")],
                [("Der Antrag ＿ geprüft.", ["wird", "ist", "werden", "hat"], "wird", "The application is being examined."),
                 ("Die Formulare werden online ＿.", ["ausgefüllt", "ausfüllen", "ausfüllt", "gefüllt aus"], "ausgefüllt", "The forms are filled in online."),
                 ("Das Rezept wird in der Apotheke ＿.", ["eingelöst", "einlösen", "eingelösen", "löst ein"], "eingelöst", "The prescription is dispensed at the pharmacy.")],
                [("In|Deutschland|wird|viel|Müll|getrennt", "In Germany a lot of rubbish is sorted.")]),
        reading("de-b1-r-leben", "Reading: living in Germany", [
            ("Deutschland", "Germany"), ("ist", "is"), ("eine", "a"), ("Demokratie", "democracy"), ("mit", "with"), ("16", "16"),
            ("Bundesländern.", "federal states"), ("Das", "the"), ("Grundgesetz", "Basic Law"), ("garantiert", "guarantees"),
            ("Meinungsfreiheit,", "freedom of expression"), ("Religionsfreiheit", "freedom of religion"), ("und", "and"),
            ("die", "the"), ("Gleichberechtigung", "equality"), ("von", "of"), ("Frauen", "women"), ("und", "and"), ("Männern.", "men"),
            ("Kinder", "children"), ("müssen", "must"), ("zur", "to"), ("Schule", "school"), ("gehen.", "go"),
        ], "Germany is a democracy with 16 federal states. The Basic Law guarantees freedom of expression, freedom of religion and equal rights for women and men. Children must go to school.",
            [("How many federal states does Germany have?", ["16", "12", "20", "8"], "16"),
             ("What does the Basic Law guarantee?", ["Freedom of expression and religion, equality", "Free housing", "A job for everyone", "Free cars"], "Freedom of expression and religion, equality"),
             ("Is school compulsory for children?", ["Yes", "No", "Only in cities", "Only after 10"], "Yes")]),
    ]},
    {"title": "Im Beruf", "icon": "🏥", "lessons": [
        grammar("de-b1-relativ", "Who, which", "Relativsätze: der Mann, der… · die Frau, die…",
                "A relative clause describes a noun; the verb goes to the end: \"der Kollege, der neben mir arbeitet\", "
                "\"das Medikament, das Sie brauchen\", \"die Patientin, die gestern da war\".",
                [("Das ist die Kollegin, die mir hilft.", "That's the colleague who helps me."), ("Das ist das Medikament, das der Arzt verschrieben hat.", "That's the medicine the doctor prescribed.")],
                [("Das ist der Chef, ＿ mich eingestellt hat.", ["der", "die", "das", "den"], "der", "That's the boss who hired me."),
                 ("Wo ist das Rezept, ＿ ich einlösen muss?", ["das", "der", "die", "dem"], "das", "Where is the prescription I have to dispense?"),
                 ("Die Patientin, die gestern ＿, hat angerufen.", ["kam", "kommen", "gekommen", "komme"], "kam", "The patient who came yesterday called.")],
                [("Ich|habe|einen|Job,|der|mir|gefällt", "I have a job that I like.")]),
        grammar("de-b1-wenn-als", "When…", "wenn (repeated / future) · als (once, in the past)",
                "Als is for a single event in the past: \"Als ich nach Deutschland kam, sprach ich kein Deutsch\". "
                "Wenn is for repeated events or the future: \"Wenn ich Notdienst habe, schlafe ich in der Apotheke\".",
                [("Als ich ankam, war alles neu.", "When I arrived, everything was new."), ("Wenn ich frei habe, lerne ich Deutsch.", "When I'm off, I learn German.")],
                [("＿ ich 2023 nach Deutschland kam, war es Winter.", ["Als", "Wenn", "Wann", "Ob"], "Als", "When I came to Germany in 2023, it was winter."),
                 ("＿ ich krank bin, rufe ich die Apotheke an.", ["Wenn", "Als", "Wann", "Dass"], "Wenn", "When I'm ill, I call the pharmacy."),
                 ("＿ beginnt Ihr Dienst?", ["Wann", "Wenn", "Als", "Ob"], "Wann", "When does your shift start?")],
                [("Wenn|ich|Fragen|habe,|frage|ich|meine|Kollegen", "When I have questions, I ask my colleagues.")]),
    ]},
]

# B2: pharmacy German (Fachsprache Pharmazie), written — preparation for the Approbation.
B2 = [
    {"title": "In der Apotheke", "icon": "💊", "lessons": [
        vocab("de-b2-apotheke", "The pharmacy", [
            ("die Offizin", "dispensary (sales area)"), ("das Rezept", "prescription"), ("rezeptpflichtig", "prescription-only"),
            ("apothekenpflichtig", "pharmacy-only"), ("rezeptfrei", "over the counter"), ("die Zuzahlung", "patient co-payment"),
            ("der Botendienst", "delivery service"), ("der Notdienst", "out-of-hours service"), ("das Arzneimittel", "medicinal product"),
            ("der Wirkstoff", "active ingredient"),
        ]),
        vocab("de-b2-darreichung", "Dosage forms", [
            ("die Tablette", "tablet"), ("die Filmtablette", "film-coated tablet"), ("die Kapsel", "capsule"), ("die Brausetablette", "effervescent tablet"),
            ("der Saft", "syrup"), ("die Tropfen", "drops"), ("die Salbe", "ointment"), ("die Creme", "cream"), ("das Zäpfchen", "suppository"),
            ("das Pflaster", "patch"),
        ]),
        grammar("de-b2-dosierung", "Dosage instructions", "dreimal täglich · vor/nach dem Essen · nüchtern · unzerkaut",
                "Dosage is given precisely: \"Nehmen Sie dreimal täglich eine Tablette\", \"morgens nüchtern\" (on an empty stomach), "
                "\"eine halbe Stunde vor dem Essen\", \"unzerkaut mit einem Glas Wasser\" (swallow whole), \"nicht länger als drei Tage ohne ärztlichen Rat\".",
                [("Nehmen Sie die Tablette morgens nüchtern ein.", "Take the tablet in the morning on an empty stomach."),
                 ("Schlucken Sie die Kapsel unzerkaut mit viel Wasser.", "Swallow the capsule whole with plenty of water."),
                 ("Bitte nicht länger als drei Tage ohne ärztlichen Rat anwenden.", "Do not use for more than three days without medical advice.")],
                [("Nehmen Sie die Tabletten dreimal ＿.", ["täglich", "tagelang", "Tages", "am Tag lang"], "täglich", "Take the tablets three times a day."),
                 ("Bitte die Kapsel ＿ schlucken.", ["unzerkaut", "zerkaut", "unkauend", "gekaut"], "unzerkaut", "Please swallow the capsule whole."),
                 ("Das Medikament wird morgens ＿ eingenommen.", ["nüchtern", "nüchtig", "leer", "hungrig"], "nüchtern", "The medicine is taken on an empty stomach in the morning."),
                 ("Nehmen Sie den Saft eine halbe Stunde ＿ dem Essen.", ["vor", "seit", "bei", "ab"], "vor", "Take the syrup half an hour before the meal.")],
                [("Bitte|nicht|mit|Milch|einnehmen", "Please do not take it with milk.")]),
        reading("de-b2-r-beipackzettel", "Reading: a package leaflet", [
            ("Ibuprofen", "ibuprofen"), ("400", "400"), ("mg.", "mg"), ("Anwendungsgebiete:", "indications"), ("leichte", "mild"),
            ("bis", "to"), ("mäßig", "moderate"), ("starke", "strong"), ("Schmerzen", "pain"), ("und", "and"), ("Fieber.", "fever"),
            ("Gegenanzeigen:", "contraindications"), ("Magen-Darm-Geschwüre,", "gastrointestinal ulcers"), ("schwere", "severe"),
            ("Herzinsuffizienz,", "heart failure"), ("letztes", "last"), ("Drittel", "third"), ("der", "of the"),
            ("Schwangerschaft.", "pregnancy"), ("Nebenwirkungen:", "side effects"), ("häufig", "frequent"),
            ("Magenbeschwerden.", "stomach complaints"),
        ], "Ibuprofen 400 mg. Indications: mild to moderately severe pain and fever. Contraindications: gastrointestinal ulcers, severe heart failure, last third of pregnancy. Side effects: frequently stomach complaints.",
            [("What is ibuprofen used for here?", ["Pain and fever", "Infections", "High blood pressure", "Allergies"], "Pain and fever"),
             ("Which is a contraindication?", ["Last third of pregnancy", "A headache", "A cold", "Age over 18"], "Last third of pregnancy"),
             ("What is a frequent side effect?", ["Stomach complaints", "Hair loss", "Insomnia", "Blurred vision"], "Stomach complaints")]),
    ]},
    {"title": "Beratungsgespräch", "icon": "🗣️", "lessons": [
        grammar("de-b2-beratung", "Counselling questions", "Für wen ist das Medikament? · Nehmen Sie andere Medikamente ein?",
                "A good counselling talk follows the questions: who is it for, what are the symptoms and since when, "
                "other medicines, allergies, pregnancy or breastfeeding, chronic diseases. Use Sie and indirect questions to stay polite.",
                [("Für wen ist das Medikament?", "Who is the medicine for?"), ("Nehmen Sie regelmäßig andere Medikamente ein?", "Do you regularly take other medicines?"),
                 ("Sind Sie schwanger oder stillen Sie?", "Are you pregnant or breastfeeding?"), ("Seit wann haben Sie die Beschwerden?", "Since when have you had the symptoms?")],
                [("＿ wen ist das Medikament?", ["Für", "Von", "Mit", "Zu"], "Für", "Who is the medicine for?"),
                 ("Haben Sie ＿ gegen bestimmte Wirkstoffe?", ["Allergien", "Allergie haben", "allergisch", "Allergiker"], "Allergien", "Do you have allergies to certain active ingredients?"),
                 ("＿ wann haben Sie den Husten?", ["Seit", "Ab", "Vor", "Bis"], "Seit", "Since when have you had the cough?"),
                 ("Nehmen Sie noch andere Medikamente ＿?", ["ein", "an", "auf", "mit"], "ein", "Do you take any other medicines?")],
                [("Darf|ich|fragen,|ob|Sie|schwanger|sind?", "May I ask whether you are pregnant?")]),
        vocab("de-b2-fach-laie", "Medical terms ↔ patient words", [
            ("die Hypertonie", "high blood pressure (patient: Bluthochdruck)"), ("der Diabetes mellitus", "diabetes (patient: Zuckerkrankheit)"),
            ("das Analgetikum", "painkiller (patient: Schmerzmittel)"), ("das Antibiotikum", "antibiotic"),
            ("die Obstipation", "constipation (patient: Verstopfung)"), ("die Diarrhö", "diarrhoea (patient: Durchfall)"),
            ("das Exanthem", "rash (patient: Hautausschlag)"), ("die Zephalgie", "headache (patient: Kopfschmerzen)"),
            ("die Emesis", "vomiting (patient: Erbrechen)"),
        ]),
        grammar("de-b2-laiensprache", "Explaining simply", "Fachsprache → Laiensprache: das heißt…",
                "With colleagues and doctors use the technical term; with patients explain it simply: "
                "\"Sie haben eine Hypertonie, das heißt, Ihr Blutdruck ist zu hoch\". Useful: das heißt, mit anderen Worten, einfach gesagt.",
                [("Das ist ein Antihistaminikum, also ein Mittel gegen Allergien.", "That's an antihistamine, so a medicine against allergies."),
                 ("Mit anderen Worten: Nehmen Sie es nicht zusammen mit Alkohol.", "In other words: don't take it with alcohol.")],
                [("Eine Obstipation, ＿ heißt, eine Verstopfung.", ["das", "der", "die", "es"], "das", "Obstipation, that is, constipation."),
                 ("Für den Patienten sagt man ＿ statt Hypertonie.", ["Bluthochdruck", "Zuckerkrankheit", "Durchfall", "Kopfschmerzen"], "Bluthochdruck", "For the patient you say Bluthochdruck instead of Hypertonie."),
                 ("Ein Analgetikum ist ein ＿.", ["Schmerzmittel", "Abführmittel", "Schlafmittel", "Hustensaft"], "Schmerzmittel", "An analgesic is a painkiller.")],
                [("Einfach|gesagt:|Ihr|Blutdruck|ist|zu|hoch", "Simply put: your blood pressure is too high.")]),
    ]},
    {"title": "Wechselwirkungen & Ärzte", "icon": "⚕️", "lessons": [
        vocab("de-b2-pharmakologie", "Pharmacology", [
            ("die Wechselwirkung", "interaction"), ("die Nebenwirkung", "side effect"), ("die Gegenanzeige", "contraindication"),
            ("die Dosierung", "dosage"), ("die Überdosierung", "overdose"), ("die Halbwertszeit", "half-life"),
            ("verschreiben", "to prescribe"), ("absetzen", "to stop (a medicine)"), ("die Unverträglichkeit", "intolerance"),
        ]),
        grammar("de-b2-rueckfrage", "Calling the doctor", "Ich rufe an wegen… · Wäre es möglich, …?",
                "When you call a practice about a prescription: introduce yourself, say why, give the facts, propose a solution. "
                "\"Guten Tag, hier ist Frau Haddad von der Stern-Apotheke. Ich rufe wegen eines Rezepts für Herrn Weber an.\" "
                "Wegen takes the genitive (wegen eines Rezepts). Polite suggestion: \"Wäre es möglich, stattdessen … zu verordnen?\".",
                [("Ich rufe wegen eines Rezepts für Frau Müller an.", "I'm calling about a prescription for Mrs Müller."),
                 ("Mir ist eine mögliche Wechselwirkung aufgefallen.", "I noticed a possible interaction."),
                 ("Wäre es möglich, die Dosierung zu überprüfen?", "Would it be possible to check the dosage?")],
                [("Ich rufe ＿ eines Rezepts an.", ["wegen", "für", "über", "mit"], "wegen", "I'm calling about a prescription."),
                 ("Mir ist eine Wechselwirkung ＿.", ["aufgefallen", "aufgefällt", "auffallen", "fiel auf"], "aufgefallen", "I noticed an interaction."),
                 ("＿ es möglich, ein anderes Präparat zu verordnen?", ["Wäre", "Würde", "Hätte", "Wird"], "Wäre", "Would it be possible to prescribe another product?")],
                [("Hier|ist|Frau|Haddad|von|der|Stern-Apotheke", "This is Ms Haddad from the Stern pharmacy.")]),
        reading("de-b2-r-wechselwirkung", "Reading: an interaction note", [
            ("Patient,", "patient"), ("72", "72"), ("Jahre,", "years"), ("nimmt", "takes"), ("Marcumar", "Marcumar (phenprocoumon)"),
            ("wegen", "because of"), ("Vorhofflimmern.", "atrial fibrillation"), ("Heute", "today"), ("möchte", "wants"), ("er", "he"),
            ("Ibuprofen", "ibuprofen"), ("gegen", "against"), ("Rückenschmerzen", "back pain"), ("kaufen.", "to buy"),
            ("Ibuprofen", "ibuprofen"), ("erhöht", "increases"), ("das", "the"), ("Blutungsrisiko.", "bleeding risk"),
            ("Empfehlung:", "recommendation"), ("Paracetamol", "paracetamol"), ("in", "in"), ("niedriger", "low"), ("Dosierung", "dose"),
            ("und", "and"), ("Rücksprache", "consultation"), ("mit", "with"), ("dem", "the"), ("Hausarzt.", "GP"),
        ], "Patient, 72 years old, takes Marcumar for atrial fibrillation. Today he wants to buy ibuprofen for back pain. Ibuprofen increases the risk of bleeding. Recommendation: paracetamol at a low dose and consultation with the GP.",
            [("Why is ibuprofen a problem for this patient?", ["It increases the bleeding risk with Marcumar", "It's too expensive", "He's too young", "It causes drowsiness"], "It increases the bleeding risk with Marcumar"),
             ("What does the pharmacist recommend?", ["Low-dose paracetamol and talking to the GP", "A double dose of ibuprofen", "Stopping Marcumar", "Nothing"], "Low-dose paracetamol and talking to the GP"),
             ("Why does the patient take Marcumar?", ["Atrial fibrillation", "Back pain", "Diabetes", "A cold"], "Atrial fibrillation")]),
    ]},
]

OUTLINE = {
    "C1": [
        ("Fachsprachprüfung Pharmazie", "🎓", [("de-c1-fsp-beratung", "Patient counselling (exam)", "Beratungsgespräch mit einem Patienten simulieren"),
                                              ("de-c1-fsp-kollegen", "Pharmacist to pharmacist (exam)", "Gespräch unter Apothekern, Fachbegriffe in Laiensprache übersetzen"),
                                              ("de-c1-fsp-notiz", "Written note (exam)", "Schriftliche Notiz zu einem Patientenfall"),
                                              ("de-c1-amtssprache", "Official letters", "Bescheide verstehen, Widerspruch einlegen")]),
        ("Lesen", "📖", [("de-c1-lesen", "Reading: a medical guideline", "an excerpt of a treatment guideline")]),
    ],
    "C2": [
        ("Feinheiten", "🎭", [("de-c2-redewendungen", "Idioms", "Redewendungen: Daumen drücken, ins Fettnäpfchen treten"),
                             ("de-c2-dialekte", "Regional German", "Bairisch, Schwäbisch, Sächsisch verstehen"),
                             ("de-c2-literatur", "Literary German", "Texte von Kafka und Mascha Kaléko lesen")]),
        ("Lesen", "📖", [("de-c2-lesen", "Reading: a literary text", "a short passage of contemporary fiction")]),
    ],
}

LEVEL_INFO = [
    ("A1", "Start Deutsch 1", "Beginner", "From zero: sounds, first words, introductions, forms, family, shopping, daily routine"),
    ("A2", "DTZ A2", "Elementary", "Doctor, offices and appointments, work, looking for a flat"),
    ("B1", "DTZ B1", "Intermediate", "Formal emails, life in Germany, at work — the level for settlement and citizenship"),
    ("B2", "B2 + Pharmazie", "Upper-intermediate", "Pharmacy German: dosage, package leaflets, counselling, interactions, calling doctors"),
    ("C1", "FSP Pharmazie", "Advanced", "Fachsprachprüfung for pharmacists: patient talk, written note, pharmacist-to-pharmacist talk"),
    ("C2", "Goethe C2", "Mastery", "Idioms, regional German, literature"),
]


add_words(A1)


def build():
    written = {"A1": A1, "A2": A2, "B1": B1, "B2": B2}
    levels = []
    for lid, exam, name, desc in LEVEL_INFO:
        units = written.get(lid) or [
            {"title": t, "icon": ic, "ai": True,
             "lessons": [{"id": i, "title": tt, "point": p, "type": "reading" if i.endswith("lesen") else "grammar", "ai": True, "level": lid}
                         for i, tt, p in ls]} for t, ic, ls in OUTLINE[lid]]
        for i, u in enumerate(units):
            u.setdefault("color", UNIT_COLORS[i % len(UNIT_COLORS)])
        levels.append({"id": lid, "jlpt": exam, "name": name, "desc": desc, "units": units, "ai": lid not in written})
    return {"lang": "de", "levels": levels}


if __name__ == "__main__":
    course = build()
    n = check(course)
    words = check_words(course)
    out = os.path.join(os.path.dirname(__file__), "..", "assets", "content", "de.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(course, f, ensure_ascii=False)
    written = sum(1 for lv in course["levels"] for u in lv["units"] for l in u["lessons"] if not l.get("ai"))
    print(f"de.json: {n} lessons, {written} written, {words} A1 words")
