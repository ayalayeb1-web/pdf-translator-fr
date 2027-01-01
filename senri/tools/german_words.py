"""A1 word lists for the German course, each word with an example sentence.
One line per word: German (; plural) | English | example | translation. Used by german_course.py.
"""

# (unit title, icon, [(lesson id, title, words)]): an existing unit gets the lessons at its end, a new one is created.
WORDS = [
    ("Hallo!", "👋", [
        ("de-a1-w-menschen", "People", """
der Mann; die Männer|man|Der Mann wohnt hier.|The man lives here.
die Frau; die Frauen|woman / Mrs|Die Frau kommt aus Algerien.|The woman comes from Algeria.
das Kind; die Kinder|child|Das Kind ist fünf Jahre alt.|The child is five years old.
der Junge; die Jungen|boy|Der Junge heißt Karim.|The boy is called Karim.
das Mädchen; die Mädchen|girl|Das Mädchen lernt Deutsch.|The girl is learning German.
der Freund; die Freunde|friend (m)|Mein Freund heißt Paul.|My friend is called Paul.
die Freundin; die Freundinnen|friend (f)|Meine Freundin wohnt in Berlin.|My friend lives in Berlin.
der Nachbar; die Nachbarn|neighbour|Mein Nachbar ist sehr nett.|My neighbour is very nice.
die Leute|people|Die Leute hier sind freundlich.|The people here are friendly.
der Gast; die Gäste|guest|Heute haben wir Gäste.|We have guests today.
"""),
        ("de-a1-w-hoeflich", "Being polite", """
gute Nacht|good night|Gute Nacht, schlaf gut!|Good night, sleep well!
bis morgen|see you tomorrow|Tschüss, bis morgen!|Bye, see you tomorrow!
bis bald|see you soon|Danke für alles, bis bald!|Thanks for everything, see you soon!
herzlich willkommen|a warm welcome|Herzlich willkommen in Deutschland!|A warm welcome to Germany!
Wie geht es Ihnen?|How are you? (formal)|Guten Tag, Frau Weber. Wie geht es Ihnen?|Hello Mrs Weber. How are you?
Wie geht's?|How are you? (informal)|Hallo Paul, wie geht's?|Hi Paul, how are you?
Es tut mir leid.|I'm sorry.|Es tut mir leid. Ich bin zu spät.|I'm sorry. I'm late.
kein Problem|no problem|Kein Problem, ich warte.|No problem, I'll wait.
gern geschehen|my pleasure|Danke! – Gern geschehen.|Thanks! – My pleasure.
herzlichen Glückwunsch|congratulations|Herzlichen Glückwunsch zum Geburtstag!|Happy birthday! (congratulations)
"""),
    ]),
    ("Zahlen & Zeit", "🕐", [
        ("de-a1-w-tageszeit", "Parts of the day", """
der Morgen; die Morgen|morning|Am Morgen trinke ich Kaffee.|In the morning I drink coffee.
der Vormittag; die Vormittage|late morning|Am Vormittag habe ich Kurs.|I have a class in the late morning.
der Mittag; die Mittage|midday|Am Mittag esse ich Suppe.|At midday I eat soup.
der Nachmittag; die Nachmittage|afternoon|Am Nachmittag kommt meine Schwester.|My sister is coming in the afternoon.
der Abend; die Abende|evening|Am Abend lese ich.|I read in the evening.
die Nacht; die Nächte|night|In der Nacht schlafe ich.|At night I sleep.
die Uhr; die Uhren|clock / watch|Die Uhr ist neu.|The watch is new.
die Stunde; die Stunden|hour|Der Kurs dauert eine Stunde.|The class lasts one hour.
die Minute; die Minuten|minute|Der Bus kommt in fünf Minuten.|The bus is coming in five minutes.
die Sekunde; die Sekunden|second (time)|Eine Minute hat sechzig Sekunden.|A minute has sixty seconds.
"""),
        ("de-a1-w-kalender", "Calendar words", """
der Tag; die Tage|day|Der Tag ist lang.|The day is long.
die Woche; die Wochen|week|Die Woche hat sieben Tage.|The week has seven days.
der Monat; die Monate|month|Ich lerne seit einem Monat Deutsch.|I've been learning German for a month.
das Jahr; die Jahre|year|Das Jahr hat zwölf Monate.|The year has twelve months.
das Datum; die Daten|date|Welches Datum ist heute?|What is the date today?
der Geburtstag; die Geburtstage|birthday|Wann ist Ihr Geburtstag?|When is your birthday?
übermorgen|the day after tomorrow|Übermorgen habe ich frei.|I'm off the day after tomorrow.
vorgestern|the day before yesterday|Vorgestern war ich krank.|The day before yesterday I was ill.
bald|soon|Der Zug kommt bald.|The train is coming soon.
pünktlich|on time|Bitte kommen Sie pünktlich.|Please come on time.
"""),
        ("de-a1-w-menge", "Quantities & money", """
tausend|thousand|Die Wohnung kostet tausend Euro.|The flat costs a thousand euros.
halb|half|Ich nehme ein halbes Brot.|I'll take half a loaf.
das Kilo; die Kilos|kilo|Ein Kilo Tomaten, bitte.|A kilo of tomatoes, please.
das Gramm|gram|Ich brauche 200 Gramm Käse.|I need 200 grams of cheese.
der Liter; die Liter|litre|Ein Liter Milch kostet einen Euro.|A litre of milk costs one euro.
das Geld|money|Ich habe kein Geld dabei.|I have no money on me.
der Euro; die Euros|euro|Das kostet zehn Euro.|That costs ten euros.
der Cent; die Cents|cent|Das macht neunzig Cent.|That's ninety cents.
der Preis; die Preise|price|Der Preis ist gut.|The price is good.
das Prozent; die Prozente|per cent|Heute gibt es zehn Prozent Rabatt.|Today there's ten per cent off.
"""),
    ]),
    ("Formulare", "📝", [
        ("de-a1-w-daten", "Personal details", """
der Familienname; die Familiennamen|family name|Mein Familienname ist Haddad.|My family name is Haddad.
die Hausnummer; die Hausnummern|house number|Die Hausnummer ist 12.|The house number is 12.
der Wohnort; die Wohnorte|place of residence|Mein Wohnort ist Stuttgart.|My place of residence is Stuttgart.
die Telefonnummer; die Telefonnummern|phone number|Wie ist Ihre Telefonnummer?|What is your phone number?
das Alter|age|Bitte schreiben Sie Ihr Alter.|Please write your age.
das Geschlecht; die Geschlechter|sex / gender|Bitte kreuzen Sie das Geschlecht an.|Please tick the gender.
der Beruf; die Berufe|profession|Was sind Sie von Beruf?|What is your profession?
geschieden|divorced|Mein Bruder ist geschieden.|My brother is divorced.
männlich|male|Das Baby ist männlich.|The baby is male.
weiblich|female|Kreuzen Sie bitte „weiblich“ an.|Please tick “female”.
"""),
        ("de-a1-w-papiere", "Papers & offices", """
das Formular; die Formulare|form|Bitte füllen Sie das Formular aus.|Please fill in the form.
der Ausweis; die Ausweise|ID card|Haben Sie einen Ausweis?|Do you have an ID card?
der Pass; die Pässe|passport (everyday word)|Mein Pass ist zu Hause.|My passport is at home.
das Visum; die Visa|visa|Ich brauche ein Visum.|I need a visa.
der Brief; die Briefe|letter|Ich schreibe einen Brief.|I'm writing a letter.
die Kopie; die Kopien|copy|Ich brauche eine Kopie.|I need a copy.
das Foto; die Fotos|photo|Haben Sie ein Foto dabei?|Do you have a photo with you?
das Amt; die Ämter|public office|Das Amt ist heute geschlossen.|The office is closed today.
ausfüllen|to fill in|Ich fülle das Formular aus.|I'm filling in the form.
unterschreiben|to sign|Bitte unterschreiben Sie hier.|Please sign here.
"""),
    ]),
    ("Familie & Wohnung", "🏠", [
        ("de-a1-w-verwandte", "More family", """
der Großvater; die Großväter|grandfather|Mein Großvater ist achtzig.|My grandfather is eighty.
die Großmutter; die Großmütter|grandmother|Meine Großmutter kocht gut.|My grandmother cooks well.
die Großeltern|grandparents|Meine Großeltern wohnen in Algier.|My grandparents live in Algiers.
die Geschwister|brothers and sisters|Haben Sie Geschwister?|Do you have brothers and sisters?
der Onkel; die Onkel|uncle|Mein Onkel arbeitet in Köln.|My uncle works in Cologne.
die Tante; die Tanten|aunt|Meine Tante ist Lehrerin.|My aunt is a teacher.
der Ehemann; die Ehemänner|husband|Ihr Ehemann ist Arzt.|Her husband is a doctor.
die Ehefrau; die Ehefrauen|wife|Seine Ehefrau heißt Anna.|His wife is called Anna.
das Baby; die Babys|baby|Das Baby schläft.|The baby is sleeping.
die Familie; die Familien|family|Meine Familie ist groß.|My family is big.
"""),
        ("de-a1-w-haus", "In the house", """
das Haus; die Häuser|house|Das Haus hat drei Zimmer.|The house has three rooms.
das Schlafzimmer; die Schlafzimmer|bedroom|Das Schlafzimmer ist ruhig.|The bedroom is quiet.
das Wohnzimmer; die Wohnzimmer|living room|Wir essen im Wohnzimmer.|We eat in the living room.
die Toilette; die Toiletten|toilet|Wo ist die Toilette?|Where is the toilet?
der Balkon; die Balkone|balcony|Die Wohnung hat einen Balkon.|The flat has a balcony.
der Garten; die Gärten|garden|Die Kinder spielen im Garten.|The children are playing in the garden.
die Tür; die Türen|door|Die Tür ist offen.|The door is open.
das Fenster; die Fenster|window|Bitte machen Sie das Fenster zu.|Please close the window.
die Treppe; die Treppen|stairs|Die Treppe ist links.|The stairs are on the left.
der Schlüssel; die Schlüssel|key|Wo ist mein Schlüssel?|Where is my key?
"""),
        ("de-a1-w-moebel", "Furniture & appliances", """
der Tisch; die Tische|table|Das Buch ist auf dem Tisch.|The book is on the table.
der Stuhl; die Stühle|chair|Ich brauche noch einen Stuhl.|I need another chair.
das Bett; die Betten|bed|Das Bett ist neu.|The bed is new.
der Schrank; die Schränke|cupboard / wardrobe|Der Schrank ist sehr groß.|The wardrobe is very big.
das Sofa; die Sofas|sofa|Mein Mann schläft auf dem Sofa.|My husband is sleeping on the sofa.
die Lampe; die Lampen|lamp|Die Lampe ist kaputt.|The lamp is broken.
der Kühlschrank; die Kühlschränke|fridge|Die Milch ist im Kühlschrank.|The milk is in the fridge.
der Herd; die Herde|cooker|Der Herd ist noch heiß.|The cooker is still hot.
die Waschmaschine; die Waschmaschinen|washing machine|Die Waschmaschine ist im Bad.|The washing machine is in the bathroom.
die Dusche; die Duschen|shower|Das Bad hat eine Dusche.|The bathroom has a shower.
"""),
        ("de-a1-w-wohnen", "Living in a flat", """
wohnen|to live (somewhere)|Wir wohnen in Stuttgart.|We live in Stuttgart.
mieten|to rent|Ich möchte eine Wohnung mieten.|I'd like to rent a flat.
umziehen|to move house|Wir ziehen im Mai um.|We're moving house in May.
der Stock; die Stockwerke|floor / storey|Ich wohne im zweiten Stock.|I live on the second floor.
der Aufzug; die Aufzüge|lift|Der Aufzug ist kaputt.|The lift is broken.
die Heizung; die Heizungen|heating|Die Heizung ist kalt.|The heating is cold.
der Strom|electricity|Der Strom ist teuer.|Electricity is expensive.
der Müll|rubbish|Ich bringe den Müll weg.|I'm taking the rubbish out.
möbliert|furnished|Ist das Zimmer möbliert?|Is the room furnished?
ruhig|quiet|Die Straße ist ruhig.|The street is quiet.
"""),
    ]),
    ("Einkaufen", "🛒", [
        ("de-a1-w-obst", "Fruit & vegetables", """
der Apfel; die Äpfel|apple|Ich esse jeden Tag einen Apfel.|I eat an apple every day.
die Banane; die Bananen|banana|Die Banane ist gelb.|The banana is yellow.
die Orange; die Orangen|orange|Ich kaufe vier Orangen.|I'm buying four oranges.
die Zitrone; die Zitronen|lemon|Tee mit Zitrone, bitte.|Tea with lemon, please.
die Tomate; die Tomaten|tomato|Die Tomaten sind frisch.|The tomatoes are fresh.
die Kartoffel; die Kartoffeln|potato|Wir essen heute Kartoffeln.|We're eating potatoes today.
die Zwiebel; die Zwiebeln|onion|Ich brauche zwei Zwiebeln.|I need two onions.
die Karotte; die Karotten|carrot|Das Kind isst eine Karotte.|The child is eating a carrot.
der Salat; die Salate|salad / lettuce|Ich nehme einen Salat.|I'll have a salad.
die Gurke; die Gurken|cucumber|Die Gurke kostet 80 Cent.|The cucumber costs 80 cents.
"""),
        ("de-a1-w-lebensmittel", "Food", """
das Brötchen; die Brötchen|bread roll|Zwei Brötchen, bitte.|Two rolls, please.
die Butter|butter|Ich esse Brot mit Butter.|I eat bread with butter.
das Ei; die Eier|egg|Ich esse ein Ei zum Frühstück.|I have an egg for breakfast.
der Fisch; die Fische|fish|Am Freitag essen wir Fisch.|We eat fish on Friday.
das Hähnchen; die Hähnchen|chicken|Ich nehme Hähnchen mit Reis.|I'll have chicken with rice.
der Reis|rice|Der Reis ist fertig.|The rice is ready.
die Nudeln|pasta|Die Kinder essen gern Nudeln.|The children like pasta.
die Suppe; die Suppen|soup|Die Suppe ist heiß.|The soup is hot.
der Kuchen; die Kuchen|cake|Der Kuchen schmeckt gut.|The cake tastes good.
der Zucker|sugar|Kaffee ohne Zucker, bitte.|Coffee without sugar, please.
"""),
        ("de-a1-w-trinken", "Drinks & at the table", """
das Wasser|water|Ich trinke viel Wasser.|I drink a lot of water.
der Tee; die Tees|tea|Möchten Sie einen Tee?|Would you like a tea?
der Orangensaft; die Orangensäfte|orange juice|Ich nehme einen Orangensaft.|I'll have an orange juice.
die Flasche; die Flaschen|bottle|Eine Flasche Wasser, bitte.|A bottle of water, please.
das Glas; die Gläser|glass|Ein Glas Milch, bitte.|A glass of milk, please.
die Tasse; die Tassen|cup|Eine Tasse Kaffee, bitte.|A cup of coffee, please.
der Teller; die Teller|plate|Der Teller ist leer.|The plate is empty.
die Gabel; die Gabeln|fork|Ich brauche eine Gabel.|I need a fork.
das Messer; die Messer|knife|Das Messer ist scharf.|The knife is sharp.
der Löffel; die Löffel|spoon|Ein Löffel Zucker, bitte.|One spoon of sugar, please.
"""),
        ("de-a1-w-mahlzeiten", "Meals & restaurant", """
das Frühstück|breakfast|Das Frühstück ist um acht Uhr.|Breakfast is at eight.
das Mittagessen; die Mittagessen|lunch|Das Mittagessen ist fertig.|Lunch is ready.
das Abendessen; die Abendessen|dinner|Ich koche das Abendessen.|I'm cooking dinner.
das Restaurant; die Restaurants|restaurant|Das Restaurant ist voll.|The restaurant is full.
die Speisekarte; die Speisekarten|menu|Die Speisekarte, bitte.|The menu, please.
der Kellner; die Kellner|waiter|Der Kellner kommt gleich.|The waiter is just coming.
bestellen|to order|Ich möchte bestellen.|I'd like to order.
die Rechnung; die Rechnungen|bill / invoice|Die Rechnung, bitte.|The bill, please.
der Hunger|hunger|Ich habe Hunger.|I'm hungry.
der Durst|thirst|Haben Sie Durst?|Are you thirsty?
"""),
        ("de-a1-w-laden", "In the shop", """
das Geschäft; die Geschäfte|shop|Das Geschäft macht um neun Uhr auf.|The shop opens at nine.
die Bäckerei; die Bäckereien|bakery|Ich kaufe Brot in der Bäckerei.|I buy bread at the bakery.
der Markt; die Märkte|market|Am Samstag ist Markt.|There's a market on Saturday.
der Kunde; die Kunden|customer (m)|Der Kunde bezahlt an der Kasse.|The customer pays at the checkout.
der Verkäufer; die Verkäufer|shop assistant|Der Verkäufer ist nett.|The shop assistant is nice.
die Tüte; die Tüten|carrier bag|Brauchen Sie eine Tüte?|Do you need a bag?
das Angebot; die Angebote|special offer|Das Brot ist heute im Angebot.|Bread is on offer today.
kaufen|to buy|Ich kaufe Milch und Brot.|I'm buying milk and bread.
bezahlen|to pay|Kann ich mit Karte bezahlen?|Can I pay by card?
kosten|to cost|Was kosten die Äpfel?|How much are the apples?
"""),
    ]),
    ("Der Alltag", "☀️", [
        ("de-a1-w-verben1", "Everyday verbs 1", """
gehen|to go (on foot)|Ich gehe nach Hause.|I'm going home.
kommen|to come|Woher kommen Sie?|Where do you come from?
machen|to do / to make|Was machen Sie heute?|What are you doing today?
trinken|to drink|Ich trinke Tee.|I drink tea.
sehen|to see|Ich sehe den Bus.|I can see the bus.
geben|to give|Ich gebe Ihnen meine Nummer.|I'll give you my number.
nehmen|to take|Ich nehme den Bus.|I take the bus.
finden|to find|Ich finde meinen Schlüssel nicht.|I can't find my key.
suchen|to look for|Ich suche eine Wohnung.|I'm looking for a flat.
brauchen|to need|Ich brauche Hilfe.|I need help.
"""),
        ("de-a1-w-verben2", "Everyday verbs 2", """
sagen|to say|Was sagen Sie?|What are you saying?
fragen|to ask|Ich frage den Lehrer.|I ask the teacher.
antworten|to answer|Bitte antworten Sie auf Deutsch.|Please answer in German.
verstehen|to understand|Ich verstehe Sie gut.|I understand you well.
wissen|to know (a fact)|Ich weiß die Antwort nicht.|I don't know the answer.
kennen|to know (a person, a place)|Ich kenne Frau Weber.|I know Mrs Weber.
warten|to wait|Bitte warten Sie hier.|Please wait here.
helfen|to help|Können Sie mir helfen?|Can you help me?
bleiben|to stay|Ich bleibe zu Hause.|I'm staying at home.
beginnen|to begin|Der Kurs beginnt um neun Uhr.|The class begins at nine.
"""),
        ("de-a1-w-verben3", "Everyday verbs 3", """
öffnen|to open|Ich öffne die Tür.|I open the door.
schließen|to close|Wir schließen um acht Uhr.|We close at eight.
bringen|to bring|Bringen Sie bitte Ihren Pass.|Please bring your passport.
holen|to fetch|Ich hole die Kinder.|I'm fetching the children.
legen|to put / to lay|Ich lege das Buch auf den Tisch.|I put the book on the table.
stehen|to stand|Das Auto steht vor dem Haus.|The car is standing in front of the house.
sitzen|to sit|Wir sitzen im Garten.|We're sitting in the garden.
liegen|to lie (be lying)|Ich liege im Bett.|I'm lying in bed.
benutzen|to use|Ich benutze mein Handy.|I use my mobile phone.
zeigen|to show|Können Sie mir das zeigen?|Can you show me that?
"""),
        ("de-a1-w-tagesablauf", "My day", """
aufwachen|to wake up|Ich wache um sechs Uhr auf.|I wake up at six.
duschen|to have a shower|Ich dusche am Morgen.|I shower in the morning.
frühstücken|to have breakfast|Wir frühstücken um sieben Uhr.|We have breakfast at seven.
anfangen|to start|Die Arbeit fängt um acht Uhr an.|Work starts at eight.
aufhören|to stop / to finish|Der Regen hört auf.|The rain is stopping.
fernsehen|to watch TV|Am Abend sehe ich fern.|In the evening I watch TV.
putzen|to clean|Am Samstag putze ich die Küche.|On Saturday I clean the kitchen.
waschen|to wash|Ich wasche die Hose.|I'm washing the trousers.
aufräumen|to tidy up|Ich räume mein Zimmer auf.|I'm tidying my room.
müde|tired|Am Abend bin ich müde.|In the evening I'm tired.
"""),
    ]),
    ("Kleidung & Farben", "🧥", [
        ("de-a1-w-kleidung2", "More clothes", """
der Pullover; die Pullover|jumper|Der Pullover ist warm.|The jumper is warm.
das T-Shirt; die T-Shirts|T-shirt|Ich trage ein T-Shirt.|I'm wearing a T-shirt.
die Bluse; die Blusen|blouse|Die Bluse passt gut.|The blouse fits well.
der Rock; die Röcke|skirt|Der Rock ist zu kurz.|The skirt is too short.
die Socke; die Socken|sock|Ich suche meine Socken.|I'm looking for my socks.
der Hut; die Hüte|hat|Mein Vater trägt einen Hut.|My father is wearing a hat.
die Brille; die Brillen|glasses|Ich brauche eine neue Brille.|I need new glasses.
tragen|to wear / to carry|In der Apotheke trage ich einen Kittel.|At the pharmacy I wear a white coat.
anprobieren|to try on|Kann ich die Hose anprobieren?|Can I try on the trousers?
die Größe; die Größen|size|Welche Größe haben Sie?|What size are you?
"""),
        ("de-a1-w-adjektive1", "Describing things 1", """
braun|brown|Die Schuhe sind braun.|The shoes are brown.
grau|grey|Der Himmel ist grau.|The sky is grey.
neu|new|Meine Jacke ist neu.|My jacket is new.
alt|old|Das Haus ist sehr alt.|The house is very old.
jung|young|Die Ärztin ist noch jung.|The doctor is still young.
schön|beautiful|Die Stadt ist schön.|The town is beautiful.
lang|long|Die Hose ist zu lang.|The trousers are too long.
kurz|short|Der Weg ist kurz.|The way is short.
gut|good|Das Essen ist gut.|The food is good.
schlecht|bad|Das Wetter ist schlecht.|The weather is bad.
"""),
        ("de-a1-w-adjektive2", "Describing things 2", """
warm|warm|Das Wasser ist warm.|The water is warm.
kalt|cold|Mir ist kalt.|I'm cold.
heiß|hot|Vorsicht, der Tee ist heiß!|Careful, the tea is hot!
schnell|fast|Der Zug ist schnell.|The train is fast.
langsam|slow|Der Bus ist langsam.|The bus is slow.
einfach|easy / simple|Die Aufgabe ist einfach.|The task is easy.
schwer|heavy / difficult|Die Tasche ist schwer.|The bag is heavy.
voll|full|Der Zug ist voll.|The train is full.
leer|empty|Die Flasche ist leer.|The bottle is empty.
kaputt|broken|Mein Handy ist kaputt.|My phone is broken.
"""),
    ]),
    ("Unterwegs", "🚆", [
        ("de-a1-w-stadt", "In town", """
die Stadt; die Städte|town / city|Die Stadt ist nicht groß.|The town isn't big.
das Dorf; die Dörfer|village|Meine Eltern wohnen in einem Dorf.|My parents live in a village.
der Platz; die Plätze|square / seat|Ist dieser Platz frei?|Is this seat free?
die Brücke; die Brücken|bridge|Gehen Sie über die Brücke.|Go over the bridge.
die Kirche; die Kirchen|church|Die Kirche ist sehr alt.|The church is very old.
die Moschee; die Moscheen|mosque|Gibt es hier eine Moschee?|Is there a mosque here?
das Rathaus; die Rathäuser|town hall|Das Rathaus ist am Marktplatz.|The town hall is on the market square.
die Polizei|police|Rufen Sie die Polizei!|Call the police!
der Park; die Parks|park|Wir gehen in den Park.|We're going to the park.
das Museum; die Museen|museum|Das Museum ist am Montag zu.|The museum is closed on Mondays.
"""),
        ("de-a1-w-reise", "Travelling", """
die Reise; die Reisen|journey / trip|Gute Reise!|Have a good trip!
der Flughafen; die Flughäfen|airport|Wie komme ich zum Flughafen?|How do I get to the airport?
das Flugzeug; die Flugzeuge|plane|Das Flugzeug kommt aus Algier.|The plane is coming from Algiers.
der Koffer; die Koffer|suitcase|Mein Koffer ist schwer.|My suitcase is heavy.
die Straßenbahn; die Straßenbahnen|tram|Die Straßenbahn fährt alle zehn Minuten.|The tram runs every ten minutes.
das Taxi; die Taxis|taxi|Ich nehme ein Taxi.|I'm taking a taxi.
abfahren|to depart|Der Zug fährt um acht Uhr ab.|The train departs at eight.
ankommen|to arrive|Wann kommen wir in Köln an?|When do we arrive in Cologne?
einsteigen|to get on|Bitte steigen Sie ein!|Please get on!
aussteigen|to get off|Ich steige am Bahnhof aus.|I get off at the station.
"""),
        ("de-a1-w-wo", "Where? Position words", """
in|in / into|Ich wohne in Stuttgart.|I live in Stuttgart.
auf|on / onto|Das Buch liegt auf dem Tisch.|The book is on the table.
unter|under|Die Schuhe sind unter dem Bett.|The shoes are under the bed.
vor|in front of / before|Das Auto steht vor dem Haus.|The car is in front of the house.
hinter|behind|Der Garten ist hinter dem Haus.|The garden is behind the house.
zwischen|between|Die Bank ist zwischen der Post und dem Café.|The bank is between the post office and the café.
hier|here|Ich bin hier.|I'm here.
dort|there|Der Bahnhof ist dort.|The station is there.
weit|far|Ist es weit von hier?|Is it far from here?
in der Nähe|nearby|Gibt es eine Apotheke in der Nähe?|Is there a pharmacy nearby?
"""),
    ]),
    ("Freizeit & Termine", "📅", [
        ("de-a1-w-freizeit", "Free time", """
der Sport|sport|Ich mache gern Sport.|I like doing sport.
der Fußball|football|Mein Sohn spielt Fußball.|My son plays football.
das Kino; die Kinos|cinema|Wir gehen heute ins Kino.|We're going to the cinema today.
der Film; die Filme|film|Der Film beginnt um acht Uhr.|The film starts at eight.
das Buch; die Bücher|book|Ich lese ein Buch.|I'm reading a book.
die Zeitung; die Zeitungen|newspaper|Mein Vater liest die Zeitung.|My father is reading the newspaper.
das Lied; die Lieder|song|Das Lied ist schön.|The song is beautiful.
die Party; die Partys|party|Die Party ist am Samstag.|The party is on Saturday.
das Geschenk; die Geschenke|present|Das Geschenk ist für dich.|The present is for you.
der Urlaub; die Urlaube|holiday (time off work)|Im August habe ich Urlaub.|I'm on holiday in August.
"""),
        ("de-a1-w-freizeitverben", "Going out & inviting", """
einladen|to invite|Ich lade dich zum Essen ein.|I'm inviting you for a meal.
besuchen|to visit|Am Sonntag besuche ich meine Tante.|On Sunday I'm visiting my aunt.
feiern|to celebrate|Wir feiern meinen Geburtstag.|We're celebrating my birthday.
singen|to sing|Die Kinder singen ein Lied.|The children are singing a song.
reisen|to travel|Ich reise gern.|I like travelling.
wandern|to hike|Im Sommer wandern wir.|In summer we go hiking.
fotografieren|to take photos|Meine Schwester fotografiert gern.|My sister likes taking photos.
absagen|to cancel|Ich muss den Termin absagen.|I have to cancel the appointment.
mitkommen|to come along|Kommst du mit?|Are you coming along?
das Hobby; die Hobbys|hobby|Mein Hobby ist Kochen.|My hobby is cooking.
"""),
        ("de-a1-w-medien", "Phone & internet", """
das Handy; die Handys|mobile phone|Mein Handy ist neu.|My mobile phone is new.
der Computer; die Computer|computer|Der Computer ist langsam.|The computer is slow.
das Internet|internet|Haben Sie Internet?|Do you have internet?
die E-Mail; die E-Mails|email|Ich schreibe eine E-Mail.|I'm writing an email.
die Nachricht; die Nachrichten|message|Ich habe eine Nachricht für Sie.|I have a message for you.
der Fernseher; die Fernseher|television set|Der Fernseher ist zu laut.|The television is too loud.
das Radio; die Radios|radio|Ich höre am Morgen Radio.|I listen to the radio in the morning.
das Passwort; die Passwörter|password|Ich habe mein Passwort vergessen.|I've forgotten my password.
telefonieren|to talk on the phone|Ich telefoniere mit meiner Mutter.|I'm on the phone with my mother.
schicken|to send|Ich schicke Ihnen das Formular.|I'll send you the form.
"""),
    ]),
    ("Körper & Gesundheit", "🩺", [
        ("de-a1-w-koerper1", "The body 1", """
der Körper; die Körper|body|Mein Körper ist müde.|My body is tired.
der Kopf; die Köpfe|head|Mein Kopf tut weh.|My head hurts.
das Auge; die Augen|eye|Meine Augen sind braun.|My eyes are brown.
das Ohr; die Ohren|ear|Mein Ohr tut weh.|My ear hurts.
die Nase; die Nasen|nose|Die Nase läuft.|My nose is running.
der Mund; die Münder|mouth|Öffnen Sie bitte den Mund.|Please open your mouth.
der Zahn; die Zähne|tooth|Der Zahn tut weh.|The tooth hurts.
der Hals; die Hälse|neck / throat|Mein Hals ist rot.|My throat is red.
das Haar; die Haare|hair|Sie hat lange Haare.|She has long hair.
das Gesicht; die Gesichter|face|Ich wasche mein Gesicht.|I'm washing my face.
"""),
        ("de-a1-w-koerper2", "The body 2", """
der Arm; die Arme|arm|Mein Arm tut weh.|My arm hurts.
die Hand; die Hände|hand|Bitte waschen Sie die Hände.|Please wash your hands.
der Finger; die Finger|finger|Der Finger blutet.|The finger is bleeding.
das Bein; die Beine|leg|Mein Bein ist gebrochen.|My leg is broken.
der Fuß; die Füße|foot|Meine Füße sind kalt.|My feet are cold.
das Knie; die Knie|knee|Das Knie ist dick.|The knee is swollen.
der Rücken; die Rücken|back|Mein Rücken tut weh.|My back hurts.
der Bauch; die Bäuche|belly|Der Bauch tut weh.|My belly hurts.
das Herz; die Herzen|heart|Das Herz schlägt schnell.|The heart is beating fast.
die Haut|skin|Meine Haut ist trocken.|My skin is dry.
"""),
        ("de-a1-w-krank", "Feeling ill", """
krank|ill|Ich bin krank und bleibe zu Hause.|I'm ill and staying at home.
gesund|healthy|Obst ist gesund.|Fruit is healthy.
der Schmerz; die Schmerzen|pain|Ich habe Schmerzen.|I'm in pain.
die Kopfschmerzen|headache|Ich habe Kopfschmerzen.|I have a headache.
die Bauchschmerzen|stomach ache|Das Kind hat Bauchschmerzen.|The child has a stomach ache.
die Erkältung; die Erkältungen|cold (illness)|Ich habe eine Erkältung.|I have a cold.
der Schnupfen|runny nose|Mein Sohn hat Schnupfen.|My son has a runny nose.
die Grippe|flu|Meine Tochter hat Grippe.|My daughter has the flu.
wehtun|to hurt|Wo tut es weh?|Where does it hurt?
gute Besserung|get well soon|Auf Wiedersehen und gute Besserung!|Goodbye and get well soon!
"""),
        ("de-a1-w-apotheke", "At the pharmacy: first words", """
der Apotheker; die Apotheker|pharmacist (m)|Der Apotheker hilft mir.|The pharmacist helps me.
die Apothekerin; die Apothekerinnen|pharmacist (f)|Ich bin Apothekerin.|I'm a pharmacist.
die Krankheit; die Krankheiten|illness|Die Krankheit dauert eine Woche.|The illness lasts a week.
die Medizin|medicine (the field)|Sie studiert Medizin.|She studies medicine.
das Schmerzmittel; die Schmerzmittel|painkiller|Haben Sie ein Schmerzmittel?|Do you have a painkiller?
der Hustensaft; die Hustensäfte|cough syrup|Der Hustensaft ist für das Kind.|The cough syrup is for the child.
die Packung; die Packungen|pack|Eine Packung Tabletten, bitte.|A pack of tablets, please.
einnehmen|to take (medicine)|Ich nehme die Tablette nach dem Essen ein.|I take the tablet after the meal.
zweimal täglich|twice a day|Eine Tablette zweimal täglich.|One tablet twice a day.
schwanger|pregnant|Meine Schwester ist schwanger.|My sister is pregnant.
"""),
        ("de-a1-w-notfall", "Emergencies & hygiene", """
der Notfall; die Notfälle|emergency|Das ist ein Notfall!|This is an emergency!
der Unfall; die Unfälle|accident|Es gab einen Unfall.|There was an accident.
der Krankenwagen; die Krankenwagen|ambulance|Rufen Sie einen Krankenwagen!|Call an ambulance!
die Feuerwehr|fire brigade|Die Feuerwehr hat die Nummer 112.|The fire brigade's number is 112.
das Feuer; die Feuer|fire|Im Haus ist Feuer!|There's a fire in the house!
die Gefahr; die Gefahren|danger|Vorsicht, Gefahr!|Careful, danger!
die Seife; die Seifen|soap|Die Seife ist im Bad.|The soap is in the bathroom.
das Handtuch; die Handtücher|towel|Ich brauche ein Handtuch.|I need a towel.
die Zahnbürste; die Zahnbürsten|toothbrush|Meine Zahnbürste ist blau.|My toothbrush is blue.
der Zahnarzt; die Zahnärzte|dentist|Ich gehe zum Zahnarzt.|I'm going to the dentist.
"""),
    ]),
    ("Arbeit & Lernen", "💼", [
        ("de-a1-w-berufe", "Jobs", """
der Lehrer; die Lehrer|teacher (m)|Der Lehrer spricht langsam.|The teacher speaks slowly.
die Lehrerin; die Lehrerinnen|teacher (f)|Die Lehrerin ist sehr nett.|The teacher is very nice.
der Ingenieur; die Ingenieure|engineer|Mein Bruder ist Ingenieur.|My brother is an engineer.
die Krankenschwester; die Krankenschwestern|nurse (f, everyday word)|Die Krankenschwester arbeitet nachts.|The nurse works at night.
der Koch; die Köche|cook|Der Koch macht eine Suppe.|The cook is making a soup.
der Fahrer; die Fahrer|driver|Der Fahrer wartet vor dem Haus.|The driver is waiting in front of the house.
der Student; die Studenten|student (university)|Paul ist Student.|Paul is a student.
der Chef; die Chefs|boss (m)|Mein Chef ist im Urlaub.|My boss is on holiday.
die Hausfrau; die Hausfrauen|housewife|Meine Mutter ist Hausfrau.|My mother is a housewife.
arbeitslos|unemployed|Er ist seit Mai arbeitslos.|He's been unemployed since May.
"""),
        ("de-a1-w-arbeit", "At work", """
die Arbeit; die Arbeiten|work|Ich gehe zur Arbeit.|I'm going to work.
das Büro; die Büros|office|Das Büro ist im ersten Stock.|The office is on the first floor.
die Firma; die Firmen|company|Die Firma ist in München.|The company is in Munich.
die Pause; die Pausen|break|Wir machen eine Pause.|We're taking a break.
der Feierabend; die Feierabende|end of the working day|Um fünf Uhr habe ich Feierabend.|I finish work at five.
verdienen|to earn|Wie viel verdienen Sie?|How much do you earn?
die Erfahrung; die Erfahrungen|experience|Ich habe drei Jahre Erfahrung.|I have three years' experience.
das Team; die Teams|team|Das Team ist klein.|The team is small.
Teilzeit|part-time|Ich arbeite Teilzeit.|I work part-time.
Vollzeit|full-time|Er arbeitet Vollzeit.|He works full-time.
"""),
        ("de-a1-w-schule", "School & class", """
die Schule; die Schulen|school|Die Schule beginnt um acht Uhr.|School starts at eight.
der Kurs; die Kurse|course|Der Kurs ist am Abend.|The course is in the evening.
die Universität; die Universitäten|university|Ich war an der Universität in Algier.|I was at the university in Algiers.
die Hausaufgabe; die Hausaufgaben|homework|Ich mache meine Hausaufgaben.|I'm doing my homework.
das Wort; die Wörter|word|Ich verstehe das Wort nicht.|I don't understand the word.
der Satz; die Sätze|sentence|Bitte schreiben Sie einen Satz.|Please write a sentence.
die Sprache; die Sprachen|language|Ich spreche drei Sprachen.|I speak three languages.
der Stift; die Stifte|pen|Haben Sie einen Stift?|Do you have a pen?
das Papier; die Papiere|paper|Ich brauche Papier und einen Stift.|I need paper and a pen.
das Heft; die Hefte|exercise book|Das Wort steht in meinem Heft.|The word is in my exercise book.
"""),
        ("de-a1-w-lernen", "Learning verbs", """
wiederholen|to repeat|Können Sie das bitte wiederholen?|Can you repeat that, please?
erklären|to explain|Der Lehrer erklärt die Aufgabe.|The teacher explains the task.
üben|to practise|Ich übe jeden Tag.|I practise every day.
buchstabieren|to spell|Bitte buchstabieren Sie Ihren Namen.|Please spell your name.
übersetzen|to translate|Können Sie das übersetzen?|Can you translate that?
vergessen|to forget|Ich vergesse viele Wörter.|I forget a lot of words.
studieren|to study (at university)|Meine Schwester studiert in Algier.|My sister studies in Algiers.
bestehen|to pass (an exam)|Ich möchte die Prüfung bestehen.|I'd like to pass the exam.
der Fehler; die Fehler|mistake|Der Satz hat einen Fehler.|The sentence has a mistake.
das Zeugnis; die Zeugnisse|certificate / school report|Ich brauche mein Zeugnis.|I need my certificate.
"""),
    ]),
    ("Wetter & Gefühle", "🌦️", [
        ("de-a1-w-wetter", "Weather & seasons", """
das Wetter|weather|Wie ist das Wetter?|What's the weather like?
die Sonne|sun|Die Sonne scheint.|The sun is shining.
der Regen|rain|Der Regen ist kalt.|The rain is cold.
der Schnee|snow|Im Januar gibt es Schnee.|There's snow in January.
der Wind; die Winde|wind|Der Wind ist stark.|The wind is strong.
der Frühling|spring|Im Frühling ist es schön.|It's lovely in spring.
der Sommer; die Sommer|summer|Im Sommer ist es heiß.|It's hot in summer.
der Herbst|autumn|Im Herbst regnet es viel.|It rains a lot in autumn.
der Winter; die Winter|winter|Der Winter ist lang.|The winter is long.
regnen|to rain|Es regnet heute.|It's raining today.
"""),
        ("de-a1-w-natur", "Nature & animals", """
der Baum; die Bäume|tree|Der Baum ist groß.|The tree is big.
die Blume; die Blumen|flower|Ich kaufe Blumen für meine Mutter.|I'm buying flowers for my mother.
der Wald; die Wälder|forest|Wir wandern im Wald.|We're hiking in the forest.
der Berg; die Berge|mountain|Der Berg ist hoch.|The mountain is high.
das Meer; die Meere|sea|Im Sommer fahren wir ans Meer.|In summer we go to the sea.
der Fluss; die Flüsse|river|Der Rhein ist ein Fluss.|The Rhine is a river.
der Hund; die Hunde|dog|Der Hund ist lieb.|The dog is gentle.
die Katze; die Katzen|cat|Die Katze schläft auf dem Sofa.|The cat is sleeping on the sofa.
das Tier; die Tiere|animal|Haben Sie Tiere?|Do you have any animals?
die Luft|air|Die Luft ist gut hier.|The air is good here.
"""),
        ("de-a1-w-gefuehle", "Feelings & character", """
glücklich|happy|Ich bin sehr glücklich.|I'm very happy.
traurig|sad|Warum bist du traurig?|Why are you sad?
nett|nice|Die Nachbarn sind nett.|The neighbours are nice.
freundlich|friendly|Die Ärztin ist freundlich.|The doctor is friendly.
wichtig|important|Der Termin ist wichtig.|The appointment is important.
interessant|interesting|Der Film ist interessant.|The film is interesting.
langweilig|boring|Das Buch ist langweilig.|The book is boring.
lustig|funny|Mein Onkel ist lustig.|My uncle is funny.
die Angst; die Ängste|fear|Ich habe Angst.|I'm afraid.
lieben|to love|Ich liebe meine Familie.|I love my family.
"""),
    ]),
    ("Kleine Wörter", "🧩", [
        ("de-a1-w-verbinden", "Linking words", """
und|and|Ich spreche Arabisch und Französisch.|I speak Arabic and French.
oder|or|Möchten Sie Tee oder Kaffee?|Would you like tea or coffee?
aber|but|Ich bin müde, aber ich lerne.|I'm tired, but I'm studying.
denn|because (main clause)|Ich bleibe hier, denn ich bin krank.|I'm staying here because I'm ill.
auch|also|Ich komme auch.|I'm coming too.
mit|with|Ich fahre mit dem Bus.|I go by bus.
ohne|without|Tee ohne Zucker, bitte.|Tea without sugar, please.
für|for|Das ist für Sie.|That's for you.
von|from / of|Das ist die Tasche von Anna.|That's Anna's bag.
zu|to / too|Ich gehe zu Anna.|I'm going to Anna's.
"""),
        ("de-a1-w-wieviel", "How much? How often?", """
viel|much / a lot|Ich habe viel Arbeit.|I have a lot of work.
wenig|little / not much|Ich habe wenig Zeit.|I have little time.
etwas|something / a bit|Möchten Sie etwas trinken?|Would you like something to drink?
nichts|nothing|Ich verstehe nichts.|I understand nothing.
alles|everything|Alles ist gut.|Everything is fine.
genug|enough|Danke, das ist genug.|Thank you, that's enough.
sehr|very|Das ist sehr gut.|That's very good.
oft|often|Ich gehe oft spazieren.|I often go for a walk.
selten|rarely|Ich esse selten Fleisch.|I rarely eat meat.
ungefähr|about / roughly|Es kostet ungefähr zehn Euro.|It costs about ten euros.
"""),
        ("de-a1-w-reihenfolge", "Order & time words", """
zuerst|first (of all)|Zuerst dusche ich.|First I have a shower.
dann|then|Dann frühstücke ich.|Then I have breakfast.
danach|after that|Danach gehe ich zur Arbeit.|After that I go to work.
wieder|again|Ich bin wieder gesund.|I'm healthy again.
noch|still|Ich wohne noch in Algier.|I still live in Algiers.
schon|already|Ich bin schon hier.|I'm already here.
gleich|in a moment|Ich komme gleich.|I'm coming in a moment.
seit|since / for|Ich lerne seit Mai Deutsch.|I've been learning German since May.
bis|until|Der Kurs geht bis zwölf Uhr.|The class goes on until twelve.
nur|only|Ich habe nur fünf Euro.|I only have five euros.
"""),
        ("de-a1-w-schilder", "Signs & notices", """
offen|open|Die Apotheke ist offen.|The pharmacy is open.
geschlossen|closed|Am Sonntag ist das Geschäft geschlossen.|The shop is closed on Sunday.
der Eingang; die Eingänge|entrance|Der Eingang ist rechts.|The entrance is on the right.
der Ausgang; die Ausgänge|exit|Wo ist der Ausgang?|Where is the exit?
frei|free / vacant|Ist der Stuhl frei?|Is the chair free?
besetzt|occupied / engaged|Die Toilette ist besetzt.|The toilet is occupied.
verboten|forbidden|Rauchen ist hier verboten.|Smoking is forbidden here.
ziehen|to pull|An dieser Tür müssen Sie ziehen.|You have to pull this door.
drücken|to push / to press|Bitte drücken Sie hier.|Please press here.
rauchen|to smoke|Ich rauche nicht.|I don't smoke.
"""),
    ]),
]


def lesson(lid, title, block):
    items = []
    for line in block.strip().split("\n"):
        word, en, example, example_en = line.split("|")
        term, _, plural = word.partition("; ")
        items.append({"id": f"vocab:{term}", "jp": term, "romaji": term, "en": en, "ex": example, "exEn": example_en}
                     | ({"kana": f"Pl. {plural}"} if plural else {}))
    return {"id": lid, "title": title, "type": "vocab", "items": items}


def add_words(units):
    """Adds the word lessons to the A1 units; new units go just before the last one (exam practice)."""
    by_title = {u["title"]: u for u in units}
    for title, icon, lessons in WORDS:
        if title not in by_title:
            by_title[title] = {"title": title, "icon": icon, "lessons": []}
            units.insert(len(units) - 1, by_title[title])
        by_title[title]["lessons"] += [lesson(*l) for l in lessons]


def check_words(course):
    """No word taught twice under A1 or hidden by a later level, one meaning per word, and plausible lines."""
    first, meanings, n = {}, {}, 0
    problems = []
    for lv in course["levels"]:
        for u in lv["units"]:
            for l in u["lessons"]:
                for i in l.get("items", []):
                    if i["id"] in first and ("ex" in i or "ex" in first[i["id"]][1]):
                        problems.append(f"{i['jp']}: in {first[i['id']][0]} and {l['id']}")
                    first.setdefault(i["id"], (l["id"], i))
                    if lv["id"] == "A1":
                        n += 1
                        if meanings.setdefault(i["en"], i["jp"]) != i["jp"]:
                            problems.append(f"same meaning '{i['en']}': {meanings[i['en']]} / {i['jp']}")
                    if "ex" in i and i["ex"][-1] not in ".!?":
                        problems.append(f"{i['jp']}: {i['ex']}")
    assert not problems, "\n".join(problems)
    return n
