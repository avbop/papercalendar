from colors import Color
from events import event
from icons import Icon

HOLY_NAME = event("Most Holy Name of Jesus (II)", Color.WHITE, Icon.OP)
EPIPHANY = event("Epiphany of the Lord (I)", Color.WHITE, Icon.OP)
BAPTISM = event("Baptism of the Lord (II)", Color.WHITE, Icon.OP)
CROWN = event("Crown of Thorns (III)", Color.RED, Icon.OP)
CORPUS = event("Corpus Christi (I)", Color.WHITE, Icon.OP)
SACRED_HEART = event("Most Sacred Heart of Jesus (I)", Color.WHITE, Icon.OP)
SANGUIS = event("Sanguis Christi (I)", Color.RED, Icon.OP)
TRANSFIGURATION = event("Transfiguration of the Lord (II)", Color.WHITE, Icon.OP)
HOLY_CROSS = event("Exaltation of the Holy Cross (II)", Color.RED, Icon.OP)
CHRIST_KING = event(
    "Our Lord Jesus Christ, King of the Universe (I)", Color.WHITE, Icon.OP
)

AF1 = event("Feria (III)", Color.PURPLE, Icon.OP)
AF2 = event("Feria (II)", Color.PURPLE, Icon.OP)
A1 = event("1st Sunday of Advent (I)", Color.PURPLE, Icon.OP)
A2 = event("2nd Sunday of Advent (I)", Color.PURPLE, Icon.OP)
A3 = event("3rd Sunday of Advent (I)", Color.PINK, Icon.OP)
A4 = event("4th Sunday of Advent (I)", Color.PURPLE, Icon.OP)
C_VIGIL = event("Vigil of the Nativity of the Lord (I)", Color.PURPLE, Icon.OP)
CHRISTMAS_VIGIL = C_VIGIL
CHRISTMAS = event("Nativity of the Lord (I)", Color.WHITE, Icon.OP)
CO = event("Christmas Octave (II)", Color.WHITE, Icon.OP)
CO_SUN = event("Sunday in the Octave (II)", Color.WHITE, Icon.OP)
CO_8 = event("Octave Day of the Nativity (I)", Color.WHITE, Icon.OP)
CF = event("Feria (IV)", Color.WHITE, Icon.OP)
HOLY_FAMILY = event("Holy Family (II)", Color.WHITE, Icon.OP)
AEF = event("Feria (IV)", Color.GREEN, Icon.OP)
AE2 = event(
    "2nd Sunday after Epiphany (II)\n(1st Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AE3 = event(
    "3rd Sunday after Epiphany (II)\n(2nd Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AE4 = event(
    "4th Sunday after Epiphany (II)\n(3rd Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AE5 = event(
    "5th Sunday after Epiphany (II)\n(4th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AE6 = event(
    "6th Sunday after Epiphany (II)\n(5th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
L70 = event("Septuagesima Sunday (II)", Color.PURPLE, Icon.OP)
L60 = event("Sexagesima Sunday (II)", Color.PURPLE, Icon.OP)
L50 = event("Quinquagesima Sunday (II)", Color.PURPLE, Icon.OP)
ASH_WEDNESDAY = event("Ash Wednesday (I)", Color.PURPLE, Icon.OP)
LF = event("Feria (III)", Color.PURPLE, Icon.OP)
L1 = event("1st Sunday of Lent (I)", Color.PURPLE, Icon.OP)
L2 = event("2nd Sunday of Lent (I)", Color.PURPLE, Icon.OP)
L3 = event("3rd Sunday of Lent (I)", Color.PURPLE, Icon.OP)
L4 = event("4th Sunday of Lent (I)", Color.PINK, Icon.OP)
PASSION = event("Passion Sunday (I)", Color.PURPLE, Icon.OP)
L5 = PASSION
PALM = event("Palm Sunday (I)", Color.PURPLE, Icon.OP)
L6 = PALM
HOLY_WEEK_MON = event("Monday of Holy Week (I)", Color.PURPLE, Icon.OP)
HOLY_WEEK_TUE = event("Tuesday of Holy Week (I)", Color.PURPLE, Icon.OP)
HOLY_WEEK_WED = event("Wednesday of Holy Week (I)", Color.PURPLE, Icon.OP)
HOLY_THURSDAY = event("Holy Thursday (I)", Color.WHITE, Icon.OP)
GOOD_FRIDAY = event("Good Friday (I)", Color.BLACK, Icon.OP)
HOLY_SATURDAY = event("Holy Saturday (I)", Color.WHITE, Icon.OP)
EASTER = event("Easter Sunday (I)", Color.WHITE, Icon.OP)
E0 = EASTER
EO = event("Easter Octave (I)", Color.WHITE, Icon.OP)
EO_SUN = event("Octave of the Resurrection (I)", Color.WHITE, Icon.OP)
E1 = EO_SUN
EF = event("Feria (IV)", Color.WHITE, Icon.OP)
E2 = event(
    "2nd Sunday after Easter (II)\n(1st Sunday after Octave)", Color.WHITE, Icon.OP
)
E3 = event(
    "3rd Sunday after Easter (II)\n(2nd Sunday after Octave)", Color.WHITE, Icon.OP
)
E4 = event(
    "4th Sunday after Easter (II)\n(3rd Sunday after Octave)",
    Color.WHITE,
    Icon.OP,
)
E5 = event(
    "5th Sunday after Easter (II)\n(4th Sunday after Octave)", Color.WHITE, Icon.OP
)
ASCENSION_VIGIL = event("Vigil of the Ascension (II)", Color.WHITE, Icon.OP)
ASCENSION = event("Ascension of the Lord (I)", Color.WHITE, Icon.OP)
ASCENSION_SUN = event(
    "Sunday after the Ascension (II)\n(Sunday in the Octave of Ascension)",
    Color.WHITE,
    Icon.OP,
)
PENTECOST_VIGIL = event("Vigil of Pentecost (I)", Color.RED, Icon.OP)
PENTECOST = event("Pentecost (I)", Color.RED, Icon.OP)
PO = event("Pentecost Octave (I)", Color.RED, Icon.OP)
TRINITY = event("Trinity Sunday (I)", Color.WHITE, Icon.OP)
APF = event("Feria (IV)", Color.GREEN, Icon.OP)
AP2 = event(
    "2nd Sunday after Pentecost (II)\n(Sunday in the Octave of Corpus Christi)",
    Color.GREEN,
    Icon.OP,
)
AP3 = event(
    "3rd Sunday after Pentecost (II)\n(Sunday in the Octave of the Sacred Heart)",
    Color.GREEN,
    Icon.OP,
)
AP4 = event(
    "4th Sunday after Pentecost (II)\n(2nd Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP5 = event(
    "5th Sunday after Pentecost (II)\n(3rd Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP6 = event(
    "6th Sunday after Pentecost (II)\n(4th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP7 = event(
    "7th Sunday after Pentecost (II)\n(5th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP8 = event(
    "8th Sunday after Pentecost (II)\n(6th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP9 = event(
    "9th Sunday after Pentecost (II)\n(7th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP10 = event(
    "10th Sunday after Pentecost (II)\n(8th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP11 = event(
    "11th Sunday after Pentecost (II)\n(9th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP12 = event(
    "12th Sunday after Pentecost (II)\n(10th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP13 = event(
    "13th Sunday after Pentecost (II)\n(11th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP14 = event(
    "14th Sunday after Pentecost (II)\n(12th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP15 = event(
    "15th Sunday after Pentecost (II)\n(13th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP16 = event(
    "16th Sunday after Pentecost (II)\n(14th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP17 = event(
    "17th Sunday after Pentecost (II)\n(15th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP18 = event(
    "18th Sunday after Pentecost (II)\n(16th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP19 = event(
    "19th Sunday after Pentecost (II)\n(17th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP20 = event(
    "20th Sunday after Pentecost (II)\n(18th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP21 = event(
    "21st Sunday after Pentecost (II)\n(19th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP22 = event(
    "22nd Sunday after Pentecost (II)\n(20th Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
AP23 = event(
    "23nd Sunday after Pentecost (II)\n(21st Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)
APLAST = event(
    "Last Sunday after Pentecost (II)\n(Last Sunday after Octave)",
    Color.GREEN,
    Icon.OP,
)

BVM = event("Our Lady on Saturday (IV)", Color.WHITE, Icon.OP)
PURIFICATION_BVM = event("Purification of Our Lady (II)", Color.WHITE, Icon.OP)
APPARITION_BVM = event("Apparition of Our Lady (III)", Color.WHITE, Icon.OP)
ANNUNCIATION = event("Annunciation of Our Lady (I)", Color.WHITE, Icon.OP)
COMPASSION_BVM = event("Compassion of Our Lady (m)", Color.WHITE, Icon.OP)
MEDIATRIX = event("Our Lady, Mediatrix of all Graces (III)", Color.WHITE, Icon.OP)
QUEEN = event("Our Lady, Queen (III)", Color.WHITE, Icon.OP)
VISITATION = event("Visitation of Our Lady (II)", Color.WHITE, Icon.OP)
OL_CARMEL = event("Our Lady of Mt. Carmel (m)", Color.WHITE, Icon.OP)
OL_SNOWS = event("Our Lady of the Snows (III)", Color.WHITE, Icon.OP)
ASSUMPTION_VIGIL = event("Vigil of the Assumption (II)", Color.PURPLE, Icon.OP)
ASSUMPTION = event("Assumption of Our Lady (I)", Color.WHITE, Icon.OP)
IMMACULATE_HEART = event("Immaculate Heart of Mary (II)", Color.WHITE, Icon.OP)
NATIVITY_BVM = event("Nativity of Our Lady (II)", Color.WHITE, Icon.OP)
HOLY_NAME_BVM = event("Holy Name of Mary (III)", Color.WHITE, Icon.OP)
OL_SORROWS = event("Seven Sorrows of Mary (II)", Color.WHITE, Icon.OP)
OL_RANSOM = event("Our Lady of Ransom (m)", Color.WHITE, Icon.OP)
OL_ROSARY = event("Our Lady of the Rosary (I)", Color.WHITE, Icon.OP)
PRESENTATION_BVM = event("Presentation of Our Lady (III)", Color.WHITE, Icon.OP)
IMMACULATE_CONCEPTION = event(
    "Immaculate Conception of Our Lady (I)", Color.WHITE, Icon.OP
)
PATRONAGE_BVM = event("Patronage of Our Lady (m)", Color.WHITE, Icon.OP)

EMBER_W = event("Ember Wednesday (II)", Color.PURPLE, Icon.OP)
EMBER_F = event("Ember Friday (II)", Color.PURPLE, Icon.OP)
EMBER_S = event("Ember Saturday (II)", Color.PURPLE, Icon.OP)
EMBER_W_P = event("Ember Wednesday (I)", Color.RED, Icon.OP)
EMBER_F_P = event("Ember Friday (I)", Color.RED, Icon.OP)
EMBER_S_P = event("Ember Saturday (I)", Color.RED, Icon.OP)

ZEDISLAVA = event("St. Zedislava (III)", Color.WHITE, Icon.OP)
HILARY = event("St. Hilary (III)", Color.WHITE, Icon.OP)
FELIX = event("St. Felix (m)", Color.RED, Icon.OP)
FRANCIS_CAPILLAS = event("St. Francis de Capillas (III)", Color.RED, Icon.OP)
MAURUS = event("St. Maurus (m)", Color.WHITE, Icon.OP)
PAUL_HERMIT = event("St. Paul the first hermit (m)", Color.WHITE, Icon.OP)
MARCELLUSI = event("St. Marcellus I (m)", Color.RED, Icon.OP)
ANTHONY = event("St. Anthony (III)", Color.WHITE, Icon.OP)

MARGARET_HUNGARY = event("St. Margaret of Hungary (III)", Color.WHITE, Icon.OP)
PRISCA = event("St. Prisca (m)", Color.RED, Icon.OP)
FABIAN_SEBASTIAN = event("Ss. Fabian and Sebastian (III)", Color.RED, Icon.OP)
AGNES = event("St. Agnes (III)", Color.RED, Icon.OP)
VINCENT = event("St. Vincent (III)", Color.RED, Icon.OP)
RAYMOND_PENAFORT = event("St. Raymond of Peñafort (III)", Color.WHITE, Icon.OP)
EMERENTIANA = event("St. Emerentiana (m)", Color.RED, Icon.OP)
PAUL_CONVERSION = event("Conversion of St. Paul (III)", Color.WHITE, Icon.OP)
TIMOTHY = event("St. Timothy (m)", Color.RED, Icon.OP)
POLYCARP = event("St. Timothy (m)", Color.RED, Icon.OP)
JOHN_CHRYSOSTOM = event("St. John Chrysostom (III)", Color.WHITE, Icon.OP)
JULIAN = event("St. Julian (m)", Color.WHITE, Icon.OP)
PETER_NOLASCUS = event("St. Peter Nolascus (III)", Color.WHITE, Icon.OP)
FRANCIS_SALES = event("St. Francis de Sales (III)", Color.WHITE, Icon.OP)
MARTINA = event("St. Martina (m)", Color.RED, Icon.OP)
JOHN_BOSCO = event("St. John Bosco (III)", Color.WHITE, Icon.OP)
IGNATIUS = event("St. Ignatius (III)", Color.RED, Icon.OP)
BLAISE = event("St. Blaise (m)", Color.RED, Icon.OP)
ANDREW_CORSINI = event("St. Andrew Corsini (III)", Color.WHITE, Icon.OP)
AGATHA = event("St. Agatha (III)", Color.RED, Icon.OP)
VEDAST_AMAND = event("Ss. Vedast and Amand (IV)", Color.WHITE, Icon.OP)
ROMUALD = event("St. Romuald (III)", Color.WHITE, Icon.OP)
JOHN_MATHA = event("St. John of Matha (III)", Color.WHITE, Icon.OP)
CYRIL_ALEXANDRIA = event("St. Cyril of Alexandria (III)", Color.WHITE, Icon.OP)
SCHOLASTICA = event("St. Scholastica (III)", Color.WHITE, Icon.OP)
SEVEN_FOUNDERS = event("Seven Holy Servite Founders (III)", Color.WHITE, Icon.OP)
CATHERINE_RICCI = event("St. Catherine de Ricci (III)", Color.WHITE, Icon.OP)
HENRY_SUSO = event("St. Henry Suso (III)", Color.WHITE, Icon.OP)
JORDAN_SAXONY = event("St. Jordan of Saxony (III)", Color.WHITE, Icon.OP)
VALENTINE = event("St. Valentine (m)", Color.RED, Icon.OP)
REGINALD = event("Bl. Reginald (m)", Color.WHITE, Icon.OP)
JOHN_FIESOLE = event("Bl. John of Fiesole (m)", Color.WHITE, Icon.OP)
CHAIR_PETER = event("Chair of St. Peter (II)", Color.WHITE, Icon.OP)
PETER_DAMIAN = event("St. Peter Damian (III)", Color.WHITE, Icon.OP)
PETER_CHAIR = event("Chair of St. Peter (III)", Color.WHITE, Icon.OP)
MATTHIAS = event("St. Matthias (II)", Color.RED, Icon.OP)
ALBINUS = event("St. Albinus (III)", Color.WHITE, Icon.OP)
CASIMIR = event("St. Casimir (III)", Color.WHITE, Icon.OP)
THOMAS_AQUINAS = event("St. Thomas Aquinas (I)", Color.WHITE, Icon.OP)
JOHN_GOD = event("St. John of God (III)", Color.WHITE, Icon.OP)
FRANCES_ROME = event("St. Frances of Rome (III)", Color.WHITE, Icon.OP)
GREGORY = event("St. Gregory the Great (III)", Color.WHITE, Icon.OP)
PATRICK = event("St. Patrick (III)", Color.WHITE, Icon.OP)
JOSEPH = event("St. Joseph (I)", Color.WHITE, Icon.OP)
CYRIL_JERUSALEM = event("St. Cyril of Jerusalem (III)", Color.WHITE, Icon.OP)
JOSEPH = event("St. Joseph (I)", Color.WHITE, Icon.OP)
AMBROSE_SANSEDONIUS = event("Bl. Ambrose Sansedonius (m)", Color.WHITE, Icon.OP)
BENEDICT = event("St. Benedict (III)", Color.WHITE, Icon.OP)
GABRIEL = event("St. Gabriel the Archangel (III)", Color.WHITE, Icon.OP)
JOHN_DAMASCENE = event("St. John Damascene (III)", Color.WHITE, Icon.OP)
LEO = event("St. Leo the Great (III)", Color.WHITE, Icon.OP)
TIBURTIUS = event("Ss. Tiburtius, Valerian, and Maximus (m)", Color.RED, Icon.OP)
AGNES_MONTEPULCIANO = event("St. Agnes of Montepulciano (III)", Color.WHITE, Icon.OP)
ANSELM = event("St. Anselm (III)", Color.WHITE, Icon.OP)
GEORGE = event("St. George (m)", Color.RED, Icon.OP)
MARK = event("St. Mark (II)\nGreater Litanies", Color.RED, Icon.OP)
PAUL_CROSS = event("St. Paul of the Cross (III)", Color.WHITE, Icon.OP)
LOUIS_MONTFORT = event("St. Louis de Montfort (m)", Color.WHITE, Icon.OP)
PETER_MARTYR = event("St. Peter Martyr (II)", Color.RED, Icon.OP)
CATHERINE_SIENA = event("St. Catherine of Siena (II)", Color.WHITE, Icon.OP)
JOSEPH_WORKER = event("St. Joseph the Worker (I)", Color.WHITE, Icon.OP)
ATHANASIUS = event("St. Athanasius (III)", Color.WHITE, Icon.OP)
ALEXANDER = event("Ss. Alexander, Eventius, and Theodulus (m)", Color.RED, Icon.OP)
MONICA = event("St. Monica (III)", Color.WHITE, Icon.OP)
PIUSV = event("St. Pius V (III)", Color.WHITE, Icon.OP)
STANISLAUS = event("St. Stanislaus (III)", Color.RED, Icon.OP)
GREGORY_NAZIANZEN = event("St. Gregory Nazianzen (III)", Color.WHITE, Icon.OP)
ANTONINUS = event("St. Antoninus (III)", Color.WHITE, Icon.OP)
GORDIAN = event("Ss. Gordian and Epimachus (m)", Color.RED, Icon.OP)
PHILIP_JAMES = event("Ss. Philip and James (II)", Color.RED, Icon.OP)
NEREUS = event("Ss. Nereus, Achilleus, and Pancras (m)", Color.RED, Icon.OP)
IMELDA = event("Bl. Imelda (m)", Color.WHITE, Icon.OP)
JOHN_BAPTIST_DE_LA_SALLE = event(
    "St. John Baptist de la Salle (III)", Color.WHITE, Icon.OP
)
VENANTIUS = event("St. Venantius (III)", Color.RED, Icon.OP)
PETER_CELESTINE = event("St. Peter Celestine (III)", Color.WHITE, Icon.OP)
PUDENTIANA = event("St. Pudentiana (m)", Color.WHITE, Icon.OP)
DOMINIC_TRANSLATION = event(
    "Translation of Our Holy Father Dominic (III)", Color.WHITE, Icon.OP
)
URBANI = event("St. Urban I (III)", Color.RED, Icon.OP)
PHILIP_NERI = event("St. Philip Neri (III)", Color.WHITE, Icon.OP)
BEDE = event("St. Bede the Venerable (III)", Color.WHITE, Icon.OP)
WILLIAM = event("Bls. William and companions (m)", Color.RED, Icon.OP)
PETRONILLA = event("St. Petronilla (III)", Color.WHITE, Icon.OP)
ANGELA_MERICI = event("St. Angela Merici (m)", Color.WHITE, Icon.OP)
SADOC = event("Bls. Sadoc and companions (m)", Color.RED, Icon.OP)
MARCELLINUS_PETER = event("Ss. Marcellinus and Peter (m)", Color.RED, Icon.OP)
PETER_SANZ = event("Ss. Peter Sanz and companions (m)", Color.RED, Icon.OP)
FRANCIS_CARACCIOLO = event("St. Francis Caracciolo (m)", Color.WHITE, Icon.OP)
NORBERT = event("St. Norbert (III)", Color.WHITE, Icon.OP)
MEDARD = event("St. Medard (m)", Color.WHITE, Icon.OP)
DIANA = event("Bls. Diana, Cecilia, and Amata (m)", Color.WHITE, Icon.OP)
PRIMUS = event("Ss. Primus and Felician (m)", Color.RED, Icon.OP)
JOHN_DOMINIC = event("Bl. John Dominic (m)", Color.WHITE, Icon.OP)
BARNABAS = event("St. Barnabas (III)", Color.RED, Icon.OP)
BASILIDES = event("Ss. Basilides, Cyrinus, Nabor, and Nazarius (m)", Color.RED, Icon.OP)
ANTHONY_PADUA = event("St. Anthony of Padua (III)", Color.WHITE, Icon.OP)
BASIL = event("St. Basil the Great (III)", Color.WHITE, Icon.OP)
VITUS = event("Ss. Vitus, Modest, and Crescentia (m)", Color.RED, Icon.OP)
QUIRICUS = event("Ss. Quiricus and Julitta (m)", Color.RED, Icon.OP)
EPHREM = event("St. Ephrem the Syrian (III)", Color.WHITE, Icon.OP)
MARK_MARCELLIAN = event("Ss. Mark and Marcellian (m)", Color.RED, Icon.OP)
GERVASE = event("Ss. Gervase and Protasus (m)", Color.RED, Icon.OP)
INNOCENTV = event("Bl. Innocent V (m)", Color.WHITE, Icon.OP)
BAPTIST_NATIVITY_VIGIL = event(
    "Vigil of the Nativity of St. John the Baptist (II)", Color.PURPLE, Icon.OP
)
BAPTIST_NATIVITY = event("Nativity of St. John the Baptist (I)", Color.WHITE, Icon.OP)
JOHN_PAUL = event("Ss. John and Paul (III)", Color.RED, Icon.OP)
PIER_GIORGIO = event("St. Pier Giorgio Frassati (III)", Color.WHITE, Icon.OP)
PETER_PAUL_VIGIL = event("Vigil of Ss. Peter and Paul (II)", Color.PURPLE, Icon.OP)
PETER_PAUL = event("Ss. Peter and Paul (I)", Color.RED, Icon.OP)
PAUL = event("St. Paul (III)", Color.RED, Icon.OP)
PROCESSUS = event("Ss. Processus and Martinian (m)", Color.RED, Icon.OP)
IRENAEUS = event("St. Irenaeus (III)", Color.RED, Icon.OP)
ANTHONY_ZACCARIA = event("St. Anthony Mary Zaccaria (III)", Color.WHITE, Icon.OP)
BENEDICTXI = event("Bl. Benedict XI (m)", Color.WHITE, Icon.OP)
JOHN_GORKUM = event("Ss. John of Gorkum and companions (III)", Color.RED, Icon.OP)
FISHER_MORE = event("Ss. John Fisher and Thomas More (III)", Color.RED, Icon.OP)
SEVEN_BROTHERS = event("Seven Holy Brothers (III)", Color.RED, Icon.OP)
IGNATIUS_DELGADO = event(
    "Ss. Ignatius Delgado, Dominic Henares, and companions (m)", Color.RED, Icon.OP
)
JOHN_GUALBERT = event("St. John Gualbert (III)", Color.WHITE, Icon.OP)
JAMES_VORAGINE = event("Bl. James of Voragine (m)", Color.WHITE, Icon.OP)
BONAVENTURE = event("St. Bonaventure (III)", Color.WHITE, Icon.OP)
HENRY = event("St. Henry the Emperor (III)", Color.WHITE, Icon.OP)
CESLAUS = event("Bl. Ceslaus (m)", Color.WHITE, Icon.OP)
CAMILLUS_LELLIS = event("St. Camillus de Lellis (III)", Color.WHITE, Icon.OP)
VINCENT_PAUL = event("St. Vincent de Paul (III)", Color.WHITE, Icon.OP)
JEROME_EMILIANI = event("St. Jerome Emiliani (III)", Color.WHITE, Icon.OP)
MARGARET = event("St. Margaret (m)", Color.RED, Icon.OP)
PRAXEDES = event("St. Praxedes (m)", Color.WHITE, Icon.OP)
MARY_MAGDALENE = event("St. Mary Magdalene (III)", Color.WHITE, Icon.OP)
APOLLINARIS = event("St. Apollinaris (m)", Color.RED, Icon.OP)
CHRISTINA = event("St. Christina (m)", Color.RED, Icon.OP)
JAMES = event("St. James (II)", Color.RED, Icon.OP)
CHRISTOPHER_CUCUPHATES = event("Ss. Christopher and Cucuphates (m)", Color.RED, Icon.OP)
ANNE = event("St. Anne (III)", Color.WHITE, Icon.OP)
JOSEPH_MELCHIOR = event("Bls. Joseph, Melchior, and companions (m)", Color.RED, Icon.OP)
NAZARIUS = event("Ss. Nazarius, Celsus, and Pantaleon (m)", Color.RED, Icon.OP)
MARTHA = event("St. Martha (III)", Color.WHITE, Icon.OP)
FELIX_SIMPLICIUS = event(
    "Ss. Felix, Simplicius, Faustinus, and Beatrice (m)", Color.RED, Icon.OP
)
MANNES = event("Bl. Mannes (m)", Color.WHITE, Icon.OP)
ABDON_SENNEN = event("Ss. Abdon and Sennen (m)", Color.RED, Icon.OP)
IGNATIUS_LOYOLA = event("St. Ignatius of Loyola (III)", Color.WHITE, Icon.OP)
GERMAN = event("St. German (m)", Color.WHITE, Icon.OP)
MACCABEES = event("Holy Maccabees (m)", Color.RED, Icon.OP)
ALPHONSUS_LIGUORI = event("St. Alphonsus Mary Liguori (III)", Color.WHITE, Icon.OP)
STEPHENI = event("St. Stephen I (m)", Color.RED, Icon.OP)
DOMINIC = event("Our Holy Father Dominic (I)", Color.WHITE, Icon.OP)
SIXTUS = event("Ss. Sixtus II, Felicissimus, and Agapitus (m)", Color.RED, Icon.OP)
CAJETAN = event("St. Cajetan (III)", Color.WHITE, Icon.OP)
DONATUS = event("St. Donatus (m)", Color.WHITE, Icon.OP)
JANE_AZA = event("Bl. Jane of Aza (m)", Color.WHITE, Icon.OP)
CYRIACUS = event("Ss. Cyriacus, Largus, and Smaragdus (m)", Color.RED, Icon.OP)
LAWRENCE_VIGIL = event("Vigil of St. Lawrence (III)", Color.PURPLE, Icon.OP)
LAWRENCE = event("St. Lawrence (II)", Color.RED, Icon.OP)
TIBURTIUS = event("St. Tiburtius (m)", Color.RED, Icon.OP)
CLARE = event("St. Clare (III)", Color.WHITE, Icon.OP)
HIPPOLYTUS = event("Ss. Hippolytus and companions (m)", Color.RED, Icon.OP)
EUSEBIUS = event("St. Eusebius (m)", Color.WHITE, Icon.OP)
JOACHIM = event("St. Joachim (III)", Color.WHITE, Icon.OP)
HYACINTH = event("St. Hyacinth (III)", Color.WHITE, Icon.OP)
AGAPITUS = event("St. Agapitus (m)", Color.RED, Icon.OP)
BERNARD = event("St. Bernard (III)", Color.WHITE, Icon.OP)
JANE_CHANTAL = event("St. Jane Frances de Chantal (III)", Color.WHITE, Icon.OP)
TIMOTHY_SYMPHORIAN = event("Ss. Timothy and Symphorian (m)", Color.RED, Icon.OP)
BARTHOLOMEW = event("St. Bartholomew (II)", Color.RED, Icon.OP)
LOUIS = event("St. Louis the King (III)", Color.WHITE, Icon.OP)
JOSEPH_CALASANZ = event("St. Joseph Calasanz (III)", Color.WHITE, Icon.OP)
RUFUS = event("St. Rufus (m)", Color.RED, Icon.OP)
AUGUSTINE = event("St. Augustine (II)", Color.WHITE, Icon.OP)
BAPTIST_PASSION = event("Beheading of St. John the Baptist (III)", Color.RED, Icon.OP)
SABINA = event("St. Sabina (m)", Color.RED, Icon.OP)
ROSE_LIMA = event("St. Rose of Lima (III)", Color.WHITE, Icon.OP)
FELIX_ADAUCTUS = event("Ss. Felix and Adauctus (m)", Color.RED, Icon.OP)
RAYMUND_NONNATUS = event("St. Raymund Nonnatus (III)", Color.WHITE, Icon.OP)
GILES = event("St. Giles (m)", Color.WHITE, Icon.OP)
STEPHEN_HUNGARY = event("St. Stephen of Hungary (III)", Color.WHITE, Icon.OP)
PIUSX = event("St. Pius X (III)", Color.WHITE, Icon.OP)
MARCELLUS = event("St. Marcellus (m)", Color.RED, Icon.OP)
BERTRAND_GARRIGA = event("Bl. Bertrand of Garriga (m)", Color.WHITE, Icon.OP)
GORGONIUS = event("St. Gorgonius (m)", Color.RED, Icon.OP)
ALFONSO_NAVARRETE = event(
    "Ss. Alfonso Navarrete and companions (III)", Color.RED, Icon.OP
)
NICHOLAS_TOLENTINO = event("St. Nicholas of Tolentino (m)", Color.WHITE, Icon.OP)
PROTUS_HYACINTH = event("Ss. Protus and Hyacinth (m)", Color.RED, Icon.OP)
NICOMEDES = event("St. Nicomedes (m)", Color.RED, Icon.OP)
CORNELIUS_CYPRIAN = event("Ss. Cornelius and Cyprian (III)", Color.RED, Icon.OP)
EUPHEMIA = event("St. Euphemia (m)", Color.RED, Icon.OP)
FRANCIS_STIGMATA = event("Stigmata of St. Francis (m)", Color.WHITE, Icon.OP)
LAMBERT = event("St. Lambert (m)", Color.RED, Icon.OP)
JUAN_MACIAS = event("St. Juan Macías (III)", Color.WHITE, Icon.OP)
JANUARIUS = event("St. Januarius (III)", Color.RED, Icon.OP)
FRANCIS_POSADAS = event("Bl. Francis de Posadas (m)", Color.WHITE, Icon.OP)
MATTHEW = event("St. Matthew (II)", Color.RED, Icon.OP)
MAURICE = event("Ss. Maurice and companions (m)", Color.RED, Icon.OP)
COSMAS_DAMIAN = event("Ss. Cosmas and Damian (III)", Color.RED, Icon.OP)
DOMINIC_IBANEZ = event("Ss. Dominic Ibañez and companions (III)", Color.RED, Icon.OP)
MICHAEL = event("St. Michael the Archangel (I)", Color.WHITE, Icon.OP)
JEROME = event("St. Jerome (III)", Color.WHITE, Icon.OP)
REMIGIUS = event("St. Remigius (m)", Color.WHITE, Icon.OP)
GUARDIAN_ANGELS = event("Holy Guardian Angels (III)", Color.WHITE, Icon.OP)
LEODEGAR = event("St. Leodegar (m)", Color.RED, Icon.OP)
THERESE = event("St. Thérèse of the Child Jesus (III)", Color.WHITE, Icon.OP)
FRANCIS = event("Our Holy Father Francis (II)", Color.WHITE, Icon.OP)
RAYMUND_CAPUA = event("Bl. Raymund of Capua (III)", Color.WHITE, Icon.OP)
BRUNO = event("St. Bruno (III)", Color.WHITE, Icon.OP)
BRIDGET = event("St. Bridget (III)", Color.WHITE, Icon.OP)
MARK_POPE = event("St. Mark, Pope (m)", Color.WHITE, Icon.OP)
SERGIUS = event("Ss. Sergius, Bacchus, Marcellus, and Apuleius (m)", Color.RED, Icon.OP)
LOUIS_BERTRAND = event("St. Louis Bertrand (III)", Color.WHITE, Icon.OP)
DENIS = event("Ss. Denis and companions (m)", Color.RED, Icon.OP)
CALLISTUSI = event("St. Callistus I (III)", Color.RED, Icon.OP)
TERESA = event("St. Teresa of Jesus (III)", Color.WHITE, Icon.OP)
LUKE = event("St. Luke (II)", Color.RED, Icon.OP)
PETER_ALCANTARA = event("St. Peter of Alcantara (III)", Color.WHITE, Icon.OP)
URSULA = event("Ss. Ursula and companions (m)", Color.RED, Icon.OP)
RAPHAEL = event("St. Raphael the Archangel (III)", Color.WHITE, Icon.OP)
CRISPIN = event("Ss. Crispin and Crispinian (m)", Color.RED, Icon.OP)
SIMON_JUDE = event("Ss. Simon and Jude (II)", Color.RED, Icon.OP)
QUENTIN = event("St. Quentin (m)", Color.RED, Icon.OP)
ALL_SAINTS = event("All Saints (I)", Color.WHITE, Icon.OP)
ALL_SOULS = event("All Souls (II)", Color.BLACK, Icon.OP)
CHARLES_BORROMEO = event("St. Charles Borromeo (III)", Color.WHITE, Icon.OP)
VITALIS_AGRICOLA = event("Ss. Vitalis and Agricola (m)", Color.RED, Icon.OP)
MARTIN_PORRES = event("St. Martin de Porres (III)", Color.WHITE, Icon.OP)
JEROME_ET_AL = event(
    "Ss. Jerome, Valentine, Francis, Hyacinth, and companions (III)",
    Color.RED,
    Icon.OP,
)
BONAVENTURE_ET_AL = event("Bls. Bonaventure and companions (m)", Color.RED, Icon.OP)
FOUR_CROWNED = event("Four Holy Crowned Martyrs (m)", Color.RED, Icon.OP)
LATERAN = event("Dedication of the Lateran Basilica (II)", Color.WHITE, Icon.OP)
THEODORE = event("St. Theodore (m)", Color.RED, Icon.OP)
MARTIN = event("St. Martin (III)", Color.WHITE, Icon.OP)
MENNA = event("St. Menna (m)", Color.RED, Icon.OP)
ALL_SAINTS_OP = event("All Saints O.P. (II)", Color.WHITE, Icon.OP)
BRITIUS = event("St. Britius (m)", Color.WHITE, Icon.OP)
ALBERT = event("St. Albert the Great (II)", Color.WHITE, Icon.OP)
GREGORY_THAMATURGE = event("St. Gregory the Wonderworker (III)", Color.WHITE, Icon.OP)
BASILICAS_PETER_PAUL = event(
    "Dedication of the Basilicas of Ss. Peter and Paul (III)", Color.WHITE, Icon.OP
)
ELIZABETH = event("St. Elizabeth (III)", Color.WHITE, Icon.OP)
FELIX_VALOIS = event("St. Felix of Valois (III)", Color.WHITE, Icon.OP)
CECILIA = event("St. Cecilia (III)", Color.RED, Icon.OP)
CLEMENTI = event("St. Clement I (III)", Color.RED, Icon.OP)
JOHN_CROSS = event("St. John of the Cross (III)", Color.WHITE, Icon.OP)
CHRYSOGONUS = event("St. Chrysogonus (m)", Color.RED, Icon.OP)
CATHERINE_ALEXANDRIA = event("St. Catherine of Alexandria (III)", Color.RED, Icon.OP)
SATURNINUS = event("St. Saturninus (m)", Color.RED, Icon.OP)
ANDREW = event("St. Andrew (II)", Color.RED, Icon.OP)
JOHN_VERCELLI = event("St. John of Vercelli (m)", Color.WHITE, Icon.OP)
BIBIANA = event("St. Bibiana (III)", Color.RED, Icon.OP)
FRANCIS_XAVIER = event("St. Francis Xavier (III)", Color.WHITE, Icon.OP)
PETER_CHRYSOLOGUS = event("St. Peter Chrysologus (III)", Color.WHITE, Icon.OP)
BARBARA = event("St. Barbara (m)", Color.RED, Icon.OP)
NICHOLAS = event("St. Nicholas (III)", Color.WHITE, Icon.OP)
AMBROSE = event("St. Ambrose (III)", Color.WHITE, Icon.OP)
DAMASUSI = event("St. Damasus I (III)", Color.WHITE, Icon.OP)
LUCY = event("St. Lucy (III)", Color.RED, Icon.OP)
DOMINIC_SILOS = event("St. Dominic of Silos (m)", Color.WHITE, Icon.OP)
THOMAS = event("St. Thomas (II)", Color.RED, Icon.OP)
ANASTASIA = event("St. Anastasia (m)", Color.RED, Icon.OP)
STEPHEN = event("St. Stephen Protomartyr (II)", Color.RED, Icon.OP)
JOHN = event("St. John (I)", Color.WHITE, Icon.OP)
HOLY_INNOCENTS = event("Holy Innocents (II)", Color.RED, Icon.OP)
THOMAS_BECKET = event("St. Thomas Becket (III)", Color.RED, Icon.OP)
SYLVESTER = event("St. Sylvester I (III)", Color.WHITE, Icon.OP)
LITANIES_MINOR = event("Minor Litanies (m)", Color.WHITE, Icon.OP)

PARENTS = event("Deceased Parents O.P.", Color.BLACK, Icon.OP)
CEMETERIES = event("Those buried in O.P. cemeteries", Color.BLACK, Icon.OP)
BENEFACTORS = event("Deceased familiars and benefactors O.P.", Color.BLACK, Icon.OP)
BROTHERS_SISTERS = event("Deceased Brothers and Sisters O.P.", Color.BLACK, Icon.OP)
